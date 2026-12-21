import runpy, sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("D:/zepeto_work/kappa/kappa.py")
ep, kappa = g["ep"], g["kappa"]
try:
    from sklearn.metrics import cohen_kappa_score as ck
except Exception:
    ck = None
from itertools import combinations
for a, b in combinations(["오우라", "핏빗", "가민", "삼성헬스", "애플워치"], 2):
    A, B = ep[a], ep[b]
    best = []
    for lag in range(-20, 21, 2):  # 30초 단위 → ±10분
        inter = [i for i in A if i + lag in B]
        best.append((round(kappa([(A[i], B[i + lag]) for i in inter], "WLDR")[0], 3), lag * 30 // 60))
    inter = sorted(set(A) & set(B))
    s = round(ck([A[i] for i in inter], [B[i] for i in inter]), 3) if ck else "sklearn없음"
    print(a, b, "lag0", [k for k, l in best if l == 0][0], "best", max(best), "sklearn", s)
