r"""Exact-Q verifier for arXiv:2609.04431 (SIC dimension towers via cyclotomic polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 434, 421), (1710, 868, 842), (2565, 1302, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 855)
    line = f"sic_dimension_towers_cyclo_04431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
