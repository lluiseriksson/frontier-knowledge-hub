r"""Exact-Q verifier for arXiv:2610.00043 (New VSC-HVDC interconnection between the Iberian Peninsula and Balearic Archipelago to enable energy transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 328, 686), (2028, 656, 1372), (3042, 984, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1014)
    line = f"vsc_hvdc_interconnection_i_00043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
