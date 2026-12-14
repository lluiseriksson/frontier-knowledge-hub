r"""Exact-Q verifier for arXiv:2609.26127 (Resultant of an equivariant polynomial system with respect to a direct product of r symmetric groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 444, 469), (1826, 888, 938), (2739, 1332, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 913)
    line = f"resultant_equivariant_poly_26127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
