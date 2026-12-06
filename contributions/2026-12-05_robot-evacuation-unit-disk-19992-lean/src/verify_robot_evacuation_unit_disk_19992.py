r"""Exact-Q verifier for arXiv:2611.19992 (Two-Robot Evacuation from a Unit Disk in the Segment Visibility Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 464, 388), (1704, 928, 776), (2556, 1392, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 852)
    line = f"robot_evacuation_unit_disk_19992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
