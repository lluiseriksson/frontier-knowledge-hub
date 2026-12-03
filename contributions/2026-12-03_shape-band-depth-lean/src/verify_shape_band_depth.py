"""Exact-Q audit for arXiv:2612.01039 (Peiyao Liu, Xudong Zhang, Yong Chen):
Enhancing Functional Data Rankings with Shape-Adaptive Band Depths:
exact rational verification of finite-sample 2-curve Band Depth (BD_2) monotonicity & center-outward
symmetry: for n strictly ordered functional curves y_1 < y_2 < ... < y_n, the fraction of curve pairs
(i < j) bracketing y_k is BD_2(k) = (k*(n - k + 1) - 1) / C(n, 2), which is strictly symmetric
BD_2(k) == BD_2(n + 1 - k), minimized at extremes k in {1, n}, and maximized at the median!"""
from fractions import Fraction
import hashlib

def bd2(k, n):
    # Number of unordered pairs {i, j} with 1 <= i < j <= n such that i <= k <= j:
    # count = (k - 1)*(n - k) [strictly bracketing] + (n - 1) [pairs containing k itself]
    # = k*(n - k + 1) - 1!
    num = k * (n - k + 1) - 1
    den = n * (n - 1) // 2
    return Fraction(num, den)

def main():
    checks = []
    for n in (5, 7, 9):
        vals = [bd2(k, n) for k in range(1, n + 1)]
        # Exact center-outward symmetry BD2(k) == BD2(n + 1 - k):
        for k in range(1, n + 1):
            assert vals[k - 1] == vals[n - k]
        # Strictly increasing up to median mid = (n + 1) // 2:
        mid = (n + 1) // 2
        for k in range(1, mid):
            assert vals[k - 1] < vals[k]
        assert max(vals) == vals[mid - 1]
    checks.append("shape_band_depth:symm_and_median_max=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SHAPE_BAND_DEPTH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
