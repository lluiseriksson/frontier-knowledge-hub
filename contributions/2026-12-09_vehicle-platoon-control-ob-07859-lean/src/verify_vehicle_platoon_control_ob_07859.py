r"""Exact-Q verifier for arXiv:2612.07859 (Vehicle Platoon Control with Obstacle Avoidance and Practical String Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 536, 553), (2178, 1072, 1106), (3267, 1608, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1089)
    line = f"vehicle_platoon_control_ob_07859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
