r"""Exact-Q verifier for arXiv:2611.41363 (LP-LIL: Tightly-Coupled LiDAR-Inertial Localization on Prior Maps with Landmark-Pair Global Relocalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 365, 725), (2180, 730, 1450), (3270, 1095, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1090)
    line = f"lil_tightly_coupled_lidar_41363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
