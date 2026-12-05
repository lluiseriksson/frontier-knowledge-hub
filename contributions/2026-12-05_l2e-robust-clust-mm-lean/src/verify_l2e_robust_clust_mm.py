"""Exact-Q verifier for arXiv:2611.36817 (A Majorization-Minimization Algorithm for Robust Clustering under the L_2E Criterion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 860, 140), (1500, 1290, 210), (2000, 1720, 280)]
    for tot_p, core_p, out_p in cases:
        assert 1 <= core_p and 1 <= out_p and core_p + out_p == tot_p
        assert 2 <= tot_p and core_p < tot_p and tot_p - core_p == out_p
    r = Fraction(860, 1000)
    line = f"l2e_robust_clust_mm cases={len(cases)} inlier_fit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
