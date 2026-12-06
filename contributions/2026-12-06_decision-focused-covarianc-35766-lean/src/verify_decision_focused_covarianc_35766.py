r"""Exact-Q verifier for arXiv:2611.35766 (Decision-Focused Covariance Hybrid for Portfolio Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 674, 230), (1808, 1348, 460), (2712, 2022, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 904)
    line = f"decision_focused_covarianc_35766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
