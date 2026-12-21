"""기기별 수면 단계 pairwise Cohen's kappa (30초 epoch).

입력: hcsrc/out_1201_1220/sleep_stages.csv(헬스 커넥트 출처별) + 애플 건강 내보내기 xml(Apple Watch 출처만).
epoch 라벨 = epoch 가운데 시각을 덮는 단계. 비교 = 두 기기가 모두 단계를 매긴 epoch(교집합).
2분류(잠/깸)는 교집합 기준 + 합집합 기준(한쪽 세션 밖 = 깸) 두 가지.
"""
import csv, json, re, sys, statistics as st
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from itertools import combinations
import xml.etree.ElementTree as ET

HC = "D:/zepeto_work/hcsrc/out_1201_1220/sleep_stages.csv"
import glob
APPLE = [p for p in glob.glob("D:/zepeto_work/kappa/apple/apple_health_export/*.xml") if "cda" not in p][0]
OUT = "D:/zepeto_work/kappa/out"
E = 30
KST = timezone(timedelta(hours=9))
NAME = {"com.ouraring.oura": "오우라", "com.fitbit.FitbitMobile": "핏빗",
        "com.garmin.android.apps.connectmobile": "가민", "com.sec.android.app.shealth": "삼성헬스"}
MAP = {"awake": "W", "light": "L", "deep": "D", "rem": "R"}
AMAP = {"HKCategoryValueSleepAnalysisAwake": "W", "HKCategoryValueSleepAnalysisAsleepCore": "L",
        "HKCategoryValueSleepAnalysisAsleepDeep": "D", "HKCategoryValueSleepAnalysisAsleepREM": "R"}
T0 = datetime(2026, 11, 30, 12, 0, tzinfo=KST)
T1 = datetime(2026, 12, 21, 12, 0, tzinfo=KST)

segs = defaultdict(list)  # dev -> [(start, end, label)]
for r in csv.DictReader(open(HC, encoding="utf-8-sig")):
    lab = MAP.get(r["stage"])
    if not lab or r["origin"] not in NAME:
        continue
    s = datetime.strptime(r["start_local"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=KST)
    e = datetime.strptime(r["end_local"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=KST)
    segs[NAME[r["origin"]]].append((s, e, lab))

for ev, el in ET.iterparse(APPLE, events=("end",)):
    if el.tag == "Record" and el.get("type") == "HKCategoryTypeIdentifierSleepAnalysis":
        if "Watch" in (el.get("sourceName") or "") and el.get("value") in AMAP:
            s = datetime.strptime(el.get("startDate"), "%Y-%m-%d %H:%M:%S %z")
            e = datetime.strptime(el.get("endDate"), "%Y-%m-%d %H:%M:%S %z")
            if T0 <= s <= T1:
                segs["애플워치"].append((s, e, AMAP[el.get("value")]))
    el.clear()

ep = {}  # dev -> {epoch_idx: label}
for d, L in segs.items():
    m = {}
    for s, e, lab in L:
        a = int((s.timestamp() + E / 2) // E)  # 가운데가 구간 안인 첫 epoch
        b = int((e.timestamp() - E / 2) // E)
        for i in range(a, b + 1):
            mid = i * E + E / 2
            if s.timestamp() <= mid < e.timestamp():
                m[i] = lab
    ep[d] = m


def night(i):  # 깬 날 기준 밤: 정오 기준으로 묶는다
    t = datetime.fromtimestamp(i * E, KST) + timedelta(hours=12)
    return t.date().isoformat()


def kappa(pairs, cats):
    n = len(pairs)
    if n == 0:
        return None
    po = sum(1 for a, b in pairs if a == b) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[c] * cb[c] for c in cats) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else None, po


SL = lambda x: "W" if x == "W" else "S"
devs = ["오우라", "핏빗", "가민", "삼성헬스", "애플워치"]
rows, conf = [], {}
for a, b in combinations(devs, 2):
    A, B = ep[a], ep[b]
    inter = sorted(set(A) & set(B))
    nights_a, nights_b = {night(i) for i in A}, {night(i) for i in B}
    union_n = sorted(nights_a & nights_b)  # 두 기기 모두 기록한 밤
    pairs4 = [(A[i], B[i]) for i in inter]
    k4, po4 = kappa(pairs4, "WLDR")
    k2, po2 = kappa([(SL(x), SL(y)) for x, y in pairs4], "WS")
    # 합집합(두 기기 모두 기록한 밤 안에서, 한쪽 세션 밖 = 깸)
    un = sorted(i for i in (set(A) | set(B)) if night(i) in set(union_n))
    k2u, po2u = kappa([(SL(A.get(i, "W")), SL(B.get(i, "W"))) for i in un], "WS")
    per = defaultdict(list)
    for i in inter:
        per[night(i)].append((A[i], B[i]))
    pk = [kappa(v, "WLDR")[0] for v in per.values() if len(v) >= 120]
    pk = [x for x in pk if x is not None]
    cm = Counter(pairs4)
    conf[f"{a}|{b}"] = {f"{x}{y}": cm[(x, y)] for x in "WLDR" for y in "WLDR"}
    rows.append(dict(a=a, b=b, nights=len(per), hours=round(len(inter) * E / 3600, 1),
                     k4=round(k4, 3), po4=round(po4, 3), k2=round(k2, 3), po2=round(po2, 3),
                     k2u=round(k2u, 3), po2u=round(po2u, 3),
                     k4_med=round(st.median(pk), 3) if pk else None,
                     k4_min=round(min(pk), 3) if pk else None, k4_max=round(max(pk), 3) if pk else None))

import os
os.makedirs(OUT, exist_ok=True)
json.dump({"rows": rows, "conf": conf,
           "nights": {d: len({night(i) for i in ep[d]}) for d in devs},
           "hours": {d: round(len(ep[d]) * E / 3600, 1) for d in devs}},
          open(f"{OUT}/kappa.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for r in rows:
    print(r)
print({d: len({night(i) for i in ep[d]}) for d in devs})

# 단계별(한 단계 대 나머지) 카파
stage_k = {}
for key, cm in conf.items():
    pairs = [(xy[0], xy[1]) for xy, c in cm.items() for _ in range(c)]
    stage_k[key] = {s: round(kappa([(x == s, y == s) for x, y in pairs], [True, False])[0], 3) for s in "WLDR"}
    share = {}
    n = len(pairs)
    a, b = key.split("|")
    share[a] = {s: round(sum(1 for x, _ in pairs if x == s) / n, 3) for s in "WLDR"}
    share[b] = {s: round(sum(1 for _, y in pairs if y == s) / n, 3) for s in "WLDR"}
    stage_k[key]["share"] = share
    print(key, stage_k[key])
data = json.load(open(f"{OUT}/kappa.json", encoding="utf-8"))
data["stage_k"] = stage_k
data["seg_note"] = {d: None for d in devs}
json.dump(data, open(f"{OUT}/kappa.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
