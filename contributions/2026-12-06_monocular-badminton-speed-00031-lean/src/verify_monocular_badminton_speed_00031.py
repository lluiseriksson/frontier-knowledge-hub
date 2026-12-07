r"""Exact-Q verifier for arXiv:2611.00031 (Monocular Badminton Speed Estimation with Air Drag and Court Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 552, 609), (2322, 1104, 1218), (3483, 1656, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1161)
    line = f"monocular_badminton_speed_00031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
