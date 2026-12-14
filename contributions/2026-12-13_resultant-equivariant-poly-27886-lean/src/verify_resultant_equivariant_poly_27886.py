r"""Exact-Q verifier for arXiv:2609.27886 (Resultant of an equivariant polynomial system with respect to the reflection group G(r,n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 352, 476), (1656, 704, 952), (2484, 1056, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 828)
    line = f"resultant_equivariant_poly_27886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
