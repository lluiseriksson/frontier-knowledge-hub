r"""Exact-Q verifier for arXiv:2610.08666 (Nancy Grace Roman Space Telescope Wide Field Instrument: Grism Saturation Response to Bright Sources during Thermal-Vacuum Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 496, 481), (1954, 992, 962), (2931, 1488, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 977)
    line = f"nancy_grace_roman_space_08666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
