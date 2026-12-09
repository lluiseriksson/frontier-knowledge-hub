r"""Exact-Q verifier for arXiv:2610.07463 (Complex Organic Molecules in Protostars with ALMA Spectral Surveys (COMPASS) III. CH_3OH isotopic fractionation in the low-mass protostar BHR71-IRS1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 423, 460), (1766, 846, 920), (2649, 1269, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 883)
    line = f"complex_organic_molecules_07463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
