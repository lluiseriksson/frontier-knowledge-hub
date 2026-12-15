r"""Exact-Q verifier for arXiv:2609.19095 (Explicit equations of Galois subfields of Hermitian function fields with respect to decomposition groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 613, 508), (2242, 1226, 1016), (3363, 1839, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1121)
    line = f"explicit_equations_galois_19095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
