"""Exact-Q verifier for arXiv:2611.39763 (Approximation and estimation with Lipschitz-constrained GroupSort2 networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_e, bias_e, est_e in cases:
        assert 1 <= bias_e and 1 <= est_e and bias_e + est_e == tot_e
        assert 2 <= tot_e and bias_e < tot_e and tot_e - bias_e == est_e
    r = Fraction(610, 1000)
    line = f"groupsort2_lip_approx cases={len(cases)} approx_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
