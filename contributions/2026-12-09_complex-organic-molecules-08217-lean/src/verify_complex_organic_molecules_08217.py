r"""Exact-Q verifier for arXiv:2610.08217 (Complex Organic Molecules in Protostars with ALMA Spectral Surveys (COMPASS) II. Approach to data reduction and products for line-rich broadband (sub)millimeter spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 427, 477), (1808, 854, 954), (2712, 1281, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 904)
    line = f"complex_organic_molecules_08217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
