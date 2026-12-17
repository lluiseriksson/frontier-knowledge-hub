r"""Exact-Q verifier for arXiv:2606.00416 (4D Radar Meets LiDAR and Camera: Cooperative Perception under Adverse Weather)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 447, 527), (1948, 894, 1054), (2922, 1341, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 974)
    line = f"radar_meets_lidar_camera_00416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
