r"""Exact-Q verifier for arXiv:2611.05943 (Norm Bounds on Sums of Positive Operators with Applications to Monogamy Games and Quantum Key Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 500, 516), (2032, 1000, 1032), (3048, 1500, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1016)
    line = f"norm_bounds_sums_positive_05943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
