import json, html
d = json.load(open("D:/zepeto_work/kappa/out/kappa.json", encoding="utf-8"))
devs = ["오우라", "핏빗", "가민", "애플워치", "삼성헬스"]
R = {}
for r in d["rows"]:
    R[(r["a"], r["b"])] = R[(r["b"], r["a"])] = r
SK = {}
for k, v in d["stage_k"].items():
    a, b = k.split("|"); SK[(a, b)] = SK[(b, a)] = v
def word(k):
    return "거의 일치" if k > .8 else "상당히 일치" if k > .6 else "보통" if k > .4 else "약간" if k > .2 else "거의 안 맞음"
def col(k):
    t = max(0, min(1, (k - .2) / .5)); g = int(235 - t * 120); return f"rgb({g},{int(245-t*70)},{g+10})"
m = "<tr><th></th>" + "".join(f"<th>{x}</th>" for x in devs) + "</tr>"
for a in devs:
    m += f"<tr><th>{a}</th>"
    for b in devs:
        if a == b: m += "<td class=dg>—</td>"; continue
        k = R[(a, b)]["k4"]; m += f"<td style='background:{col(k)}'><b>{k:.2f}</b><br><small>{word(k)}</small></td>"
    m += "</tr>"
rows = ""
for r in sorted(d["rows"], key=lambda r: -r["k4"]):
    a, b = r["a"], r["b"]; s = SK[(a, b)]
    sam = "삼성헬스" in (a, b)
    rows += (f"<tr><td>{a} – {b}</td><td>{r['nights']}밤 · {r['hours']}시간</td><td><b>{r['k4']:.2f}</b></td>"
             f"<td>{r['k4_med']:.2f} ({r['k4_min']:.2f}~{r['k4_max']:.2f})</td><td>{r['po4']*100:.0f}%</td>"
             f"<td>{s['W']:.2f}</td><td>{s['L']:.2f}</td><td>{s['D']:.2f}</td><td>{s['R']:.2f}</td>"
             f"<td>{r['k2']:.2f} ({r['po2']*100:.0f}%)</td><td>{'—' if sam else f'{r['k2u']:.2f}'}</td></tr>")
page = f"""<!DOCTYPE html><html lang=ko><meta charset=utf-8><title>기기별 수면 단계 일치도</title>
<style>body{{font-family:'Noto Sans KR',sans-serif;max-width:980px;margin:32px auto;padding:0 16px;color:#1c1f1d;line-height:1.6}}
table{{border-collapse:collapse;margin:12px 0 24px}}td,th{{border:1px solid #d5dbd7;padding:6px 9px;text-align:center;font-size:14px}}
th{{background:#f1f4f2}}td.dg{{background:#fafafa;color:#aaa}}small{{color:#555}}h2{{margin-top:36px}}li{{margin:4px 0}}</style>
<h1>기기별 수면 단계 일치도 (Cohen's kappa, 쌍별)</h1>
<p>12월 1일~20일 · 30초 단위 · 두 기기가 모두 단계를 매긴 시간만 비교 · 단계는 깸·얕은잠·깊은잠·REM 4개.<br>
오우라·핏빗·가민·삼성헬스는 폰의 헬스 커넥트에서 출처 앱별로, 애플워치는 애플 건강 내보내기에서 꺼냈습니다.</p>
<h2>한눈에 보기 — 4단계 카파</h2><table>{m}</table>
<p><small>읽는 법(Landis & Koch): 0.21~0.40 약간 · 0.41~0.60 보통 · 0.61~0.80 상당히 일치 · 0.81 이상 거의 일치. 1이면 완전히 같고 0이면 우연 수준입니다.</small></p>
<h2>쌍별 자세히</h2>
<table><tr><th>쌍</th><th>겹친 기록</th><th>4단계 κ</th><th>밤별 κ 가운데값 (최저~최고)</th><th>4단계 일치율</th>
<th>깸 κ</th><th>얕은잠 κ</th><th>깊은잠 κ</th><th>REM κ</th><th>잠/깸 κ (일치율)</th><th>잠/깸 κ<br>(한쪽만 기록한 시간 포함)</th></tr>{rows}</table>
<h2>보이는 것</h2><ul>
<li><b>가장 잘 맞는 쌍은 오우라–핏빗(0.60)</b>, 그다음 핏빗–삼성헬스(0.60), 핏빗–애플워치(0.55). 대부분 '보통' 수준입니다.</li>
<li><b>가민이 끼면 낮습니다(0.33~0.48).</b> 가민과 짝지은 네 쌍이 아래 네 자리를 모두 차지합니다.</li>
<li><b>단계별로 보면 깊은잠이 가장 잘 맞고(0.50~0.80), REM이 그다음(가민 쌍을 빼면 0.55~0.78), 깸(0.07~0.45)과 얕은잠(0.24~0.53)이 잘 안 맞습니다.</b> 블로그 글의 '깬 횟수가 기기마다 크게 다르다'와 같은 이야기입니다.</li>
<li><b>잠/깸 2분류 카파가 일치율(84~91%)에 비해 낮은 것</b>은 시간 대부분이 잠이라서 우연 일치가 크기 때문입니다. 두 기기가 모두 잤다고 한 시간 안에서 '잠깐 깸'을 서로 다른 순간에 잡는 것이 원인입니다.</li></ul>
<h2>이 숫자를 읽을 때 주의할 것</h2><ul>
<li><b>정확도가 아니라 기기끼리의 일치도입니다.</b> 수면다원검사 같은 기준이 없어 누가 맞는지는 말할 수 없습니다.</li>
<li><b>오우라는 헬스 커넥트에 단계를 5분 단위로 묶어서 씁니다</b>(조각의 97%가 5분 배수). 30초 단위로 비교하면 경계에서 손해를 봅니다.</li>
<li><b>삼성헬스는 헬스 커넥트에 밤의 앞부분 약 3.5시간만 들어와 있습니다</b>(15밤, 총 51.5시간). 그래서 삼성헬스 쌍은 밤 앞부분만 비교한 값이고, '한쪽만 기록한 시간 포함' 값은 내지 않았습니다.</li>
<li><b>가민은 10밤, 핏빗은 16밤뿐</b>이라 핏빗–가민·가민–삼성헬스는 6밤으로 표본이 작습니다.</li>
<li>기기 시계가 어긋나서 낮게 나온 것은 아닌지 앞뒤 10분까지 밀어 봤는데, 가장 좋은 값과의 차이는 0.012 이하였습니다. 시각 어긋남 때문은 아닙니다.</li>
<li>계산은 scikit-learn의 cohen_kappa_score와 같은 값이 나오는 것을 확인했습니다.</li></ul>
<p><small>방법: 각 30초 칸의 가운데 시각을 덮는 단계로 라벨 · 깬 날 기준 정오~정오로 밤을 나눔 · 밤별 값은 두 기기가 1시간 이상 겹친 밤만 · 애플은 Core=얕은잠, InBed·Unspecified 제외.</small></p></html>"""
open("D:/zepeto_work/kappa/out/sleep_stage_kappa.html", "w", encoding="utf-8", newline="\n").write(page)
print("ok")
