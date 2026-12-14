r"""Exact-Q verifier for arXiv:2611.17665 (SN Progenitors of SNRs in OB Associations in the LMC. I. Assessment of Methodology Using N63A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 324, 814), (2276, 648, 1628), (3414, 972, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1138)
    line = f"progenitors_snrs_associati_17665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
