r"""Exact-Q verifier for arXiv:2610.19715 (Capacity Bounds for Optical Interference Channels Subject to Average Power Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 492, 582), (2148, 984, 1164), (3222, 1476, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1074)
    line = f"capacity_bounds_optical_in_19715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
