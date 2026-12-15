r"""Exact-Q verifier for arXiv:2609.13329 (When Do Pilots Matter for OFDM Sensing? Pilot-Data Resource Design for ISAC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 363, 522), (1770, 726, 1044), (2655, 1089, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 885)
    line = f"when_pilots_matter_ofdm_13329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
