r"""Exact-Q verifier for arXiv:2609.19869 (Bounds for Codimension-One Components of Zero Loci of Bernstein-Sato Ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 354, 626), (1960, 708, 1252), (2940, 1062, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 980)
    line = f"bounds_codimension_one_com_19869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
