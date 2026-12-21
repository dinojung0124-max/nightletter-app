"""헬스 커넥트 덤프 → 기기(출처 앱)별 데이터 해상도·풍부함 (2026-12-01~20, 현지 시각 시작 기준)."""
import json, statistics as st, sys
from collections import defaultdict, Counter
from datetime import datetime, timedelta, timezone, date

SRC = "D:/zepeto_work/hcsrc/raw/hc_dump_20261220.jsonl"
D0, D1 = date(2026, 12, 1), date(2026, 12, 20)
DEV = {"com.ouraring.oura": "오우라", "com.fitbit.FitbitMobile": "핏빗",
       "com.garmin.android.apps.connectmobile": "가민"}


def lt(ms, off):
    return datetime.fromtimestamp(ms / 1000, tz=timezone(timedelta(seconds=off if off is not None else 32400)))


recs = defaultdict(lambda: defaultdict(list))
for line in open(SRC, encoding="utf-8"):
    o = json.loads(line)
    d = DEV.get(o["origin"])
    if not d:
        continue
    t = o.get("s", o.get("t"))
    off = o.get("so", o.get("o"))
    if not (D0 <= lt(t, off).date() <= D1):
        continue
    recs[d][o["type"]].append(o)

out = {}
for d, R in recs.items():
    r = {"types": {k: len(v) for k, v in sorted(R.items())}}
    sleeps = R.get("SleepSessionRecord", [])
    r["sleep_nights"] = len(sleeps)
    r["first_sleep"] = min(lt(s["s"], s["so"]).date() for s in sleeps).isoformat() if sleeps else None
    win = [(s["s"], s["e"]) for s in sleeps]
    sh = sum(e - s for s, e in win) / 3.6e6
    seg = [(st_[1] - st_[0]) / 60000 for s in sleeps for st_ in s.get("stages", [])]
    r["stage_seg_min"] = {"n": len(seg), "min": min(seg) if seg else None, "median": st.median(seg) if seg else None,
                          "share_5min_multiple": round(sum(1 for x in seg if abs(x / 5 - round(x / 5)) < 1e-6) / len(seg), 2) if seg else None,
                          "stage_codes": sorted({st_[2] for s in sleeps for st_ in s.get("stages", [])})}
    # 심박
    smp = sorted(t for h in R.get("HeartRateRecord", []) for t, _ in h["smp"])
    gaps = [(b - a) / 1000 for a, b in zip(smp, smp[1:]) if b > a]
    in_sleep = sum(1 for t in smp if any(s <= t < e for s, e in win))
    days = Counter(lt(t, 32400).date() for t in smp)
    hours = Counter((lt(t, 32400).date(), lt(t, 32400).hour) for t in smp)
    r["hr"] = {"samples": len(smp), "median_gap_s": st.median(gaps) if gaps else None,
               "p90_gap_s": sorted(gaps)[int(len(gaps) * .9)] if gaps else None,
               "per_sleep_hour": round(in_sleep / sh, 1) if sh else None,
               "days": len(days), "per_day_median": st.median(days.values()) if days else None,
               "hours_with_data_share": round(len(hours) / (len(days) * 24), 2) if days else None,
               "outside_sleep_samples": len(smp) - in_sleep}
    hrv = sorted(x["t"] for x in R.get("HeartRateVariabilityRmssdRecord", []))
    hg = [(b - a) / 60000 for a, b in zip(hrv, hrv[1:]) if b - a < 3 * 3.6e6]
    r["hrv"] = {"n": len(hrv), "per_night": round(len(hrv) / max(1, len(sleeps)), 1),
                "median_gap_min": st.median(hg) if hg else None}
    def gran(tp):
        v = R.get(tp, [])
        if not v:
            return None
        dur = [(x["e"] - x["s"]) / 60000 for x in v]
        return {"n": len(v), "median_dur_min": round(st.median(dur), 1), "max_dur_min": round(max(dur), 1)}
    for tp in ["StepsRecord", "DistanceRecord", "TotalCaloriesBurnedRecord", "ActiveCaloriesBurnedRecord",
               "ElevationGainedRecord", "SpeedRecord", "SkinTemperatureRecord", "ExerciseSessionRecord"]:
        r[tp] = gran(tp)
    sk = R.get("SkinTemperatureRecord", [])
    r["skin_deltas_per_night"] = st.median(len(x.get("deltas", [])) for x in sk) if sk else None
    ex = R.get("ExerciseSessionRecord", [])
    r["exercise_types"] = Counter(x.get("ex") for x in ex)
    r["exercise_route"] = sum(1 for x in ex if x.get("route"))
    r["exercise_keys"] = sorted({k for x in ex for k in x})
    out[d] = r

for d in ["오우라", "핏빗", "가민"]:
    print("=====", d)
    for k, v in out[d].items():
        print(" ", k, v)
json.dump(out, open("D:/zepeto_work/kappa/out/hc_resolution.json", "w", encoding="utf-8", newline="\n"),
          ensure_ascii=False, indent=1, default=str)
