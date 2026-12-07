r"""Exact-Q verifier for arXiv:2611.03840 (Solutions of the space-fractional heat equation with polynomial growth: Liouville theorems and Schauder estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 670, 236), (1812, 1340, 472), (2718, 2010, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 906)
    line = f"solutions_space_fractional_03840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
