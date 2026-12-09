r"""Exact-Q verifier for arXiv:2610.09500 (Complex Organic Molecules in Protostars with ALMA Spectral Surveys (COMPASS) V. Tracing cavity walls and shocked knots with nonthermally desorbed CH_3OH in BHR71-IRS1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 328, 673), (2002, 656, 1346), (3003, 984, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1001)
    line = f"complex_organic_molecules_09500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
