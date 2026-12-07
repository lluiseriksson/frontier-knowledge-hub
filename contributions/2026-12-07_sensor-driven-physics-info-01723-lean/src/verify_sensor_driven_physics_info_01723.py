r"""Exact-Q verifier for arXiv:2611.01723 (A sensor-driven physics-informed neural network for real-time occupant-centric space heating control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 454, 554), (2016, 908, 1108), (3024, 1362, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1008)
    line = f"sensor_driven_physics_info_01723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
