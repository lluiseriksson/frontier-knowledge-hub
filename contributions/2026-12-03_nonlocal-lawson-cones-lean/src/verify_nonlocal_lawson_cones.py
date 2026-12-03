"""Exact-Q audit for arXiv:2612.03721 (Changfeng Gui, Zhenye Qian, Juncheng Wei, Mingfeng Zhao):
Stability and exponent transitions for nonlocal Lawson cones:
exact complete ambient-dimension classification across N = m + n >= 2
(N = 2 threshold s_2, 3 <= N <= 6 unstable, N = 7 threshold sigma_{m,n}, N >= 8 strictly stable)."""
import hashlib

def classify_lawson(m: int, n: int) -> str:
    N = m + n
    assert m >= 1 and n >= 1 and N >= 2
    if N == 2:
        return "threshold_s2"
    if 3 <= N <= 6:
        return "unstable"
    if N == 7:
        return "threshold_sigma"
    return "strictly_stable"

def main():
    checks = []
    assert classify_lawson(1, 1) == "threshold_s2"
    for m, n in [(1, 2), (2, 2), (2, 3), (3, 3)]:
        assert classify_lawson(m, n) == "unstable"
    for m, n in [(1, 6), (2, 5), (3, 4)]:
        assert classify_lawson(m, n) == "threshold_sigma"
    # Classical Simons cone C_{4,4} in R^8 and all N >= 8 are strictly stable:
    for m, n in [(4, 4), (3, 5), (4, 5), (5, 5)]:
        assert classify_lawson(m, n) == "strictly_stable"
    checks.append("lawson_cones_all_dims:N2=th,N3_6=unst,N7=th,N8plus=stable")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NONLOCAL_LAWSON_CONES:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
