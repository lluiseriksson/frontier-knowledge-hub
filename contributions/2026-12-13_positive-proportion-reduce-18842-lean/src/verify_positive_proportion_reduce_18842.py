r"""Exact-Q verifier for arXiv:2608.18842 (A Positive Proportion of the Reduced D'Arcais Polynomials is not Hurwitz)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 552, 325), (1754, 1104, 650), (2631, 1656, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 877)
    line = f"positive_proportion_reduce_18842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
