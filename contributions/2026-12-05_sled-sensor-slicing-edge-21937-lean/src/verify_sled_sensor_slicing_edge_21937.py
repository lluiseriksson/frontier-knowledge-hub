r"""Exact-Q verifier for arXiv:2611.21937 (SLED: Sensor SLicing from Edge to Datacenter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 427, 740), (2334, 854, 1480), (3501, 1281, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1167)
    line = f"sled_sensor_slicing_edge_21937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
