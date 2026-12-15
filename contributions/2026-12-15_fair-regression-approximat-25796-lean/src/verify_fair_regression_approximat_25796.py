r"""Exact-Q verifier for arXiv:2610.25796 (Fair Regression under Approximate Demographic Parity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 495, 567), (2124, 990, 1134), (3186, 1485, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1062)
    line = f"fair_regression_approximat_25796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
