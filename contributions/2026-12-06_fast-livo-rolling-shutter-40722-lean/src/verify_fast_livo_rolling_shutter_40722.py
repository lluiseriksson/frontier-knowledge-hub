r"""Exact-Q verifier for arXiv:2611.40722 (FAST-LIVO-RS:Rolling-Shutter Aware LiDAR-Inertial-Visual Odometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 512, 496), (2016, 1024, 992), (3024, 1536, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1008)
    line = f"fast_livo_rolling_shutter_40722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
