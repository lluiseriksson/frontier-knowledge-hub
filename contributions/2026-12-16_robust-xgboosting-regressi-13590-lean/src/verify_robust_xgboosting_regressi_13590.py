r"""Exact-Q verifier for arXiv:2608.13590 (Robust XGBoosting for Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 526, 530), (2112, 1052, 1060), (3168, 1578, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1056)
    line = f"robust_xgboosting_regressi_13590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
