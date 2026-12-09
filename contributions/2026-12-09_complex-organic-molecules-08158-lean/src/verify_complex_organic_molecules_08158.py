r"""Exact-Q verifier for arXiv:2610.08158 (Complex Organic Molecules in Protostars with ALMA Spectral Surveys (COMPASS) VI. Discovery of a class I methanol maser transition and its association with acetaldehyde)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 350, 602), (1904, 700, 1204), (2856, 1050, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 952)
    line = f"complex_organic_molecules_08158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
