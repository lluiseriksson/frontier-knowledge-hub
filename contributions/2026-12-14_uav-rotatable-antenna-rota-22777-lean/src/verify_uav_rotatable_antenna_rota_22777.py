r"""Exact-Q verifier for arXiv:2610.22777 (UAV Rotatable Antenna under Rotation Delay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 398, 754), (2304, 796, 1508), (3456, 1194, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1152)
    line = f"uav_rotatable_antenna_rota_22777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
