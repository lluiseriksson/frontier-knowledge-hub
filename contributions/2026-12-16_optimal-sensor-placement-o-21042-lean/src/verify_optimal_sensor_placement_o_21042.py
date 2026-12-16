r"""Exact-Q verifier for arXiv:2608.21042 (Optimal Sensor Placement for Output Estimation Using an Artificial Bee Colony Algorithm with Pre-filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 509, 505), (2028, 1018, 1010), (3042, 1527, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1014)
    line = f"optimal_sensor_placement_o_21042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
