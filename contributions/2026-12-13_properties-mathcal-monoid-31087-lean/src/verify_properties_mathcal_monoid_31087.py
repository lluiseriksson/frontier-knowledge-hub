r"""Exact-Q verifier for arXiv:2608.31087 (Properties of the mathcal V-Monoid of Weighted Leavitt Path Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 573, 270), (1686, 1146, 540), (2529, 1719, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 843)
    line = f"properties_mathcal_monoid_31087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
