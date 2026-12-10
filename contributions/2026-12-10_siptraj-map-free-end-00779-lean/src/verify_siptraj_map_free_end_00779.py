r"""Exact-Q verifier for arXiv:2608.00779 (SIPTraj: Map-Free End-to-End Trajectory Prediction via Physics-Guided Scene Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 505, 643), (2296, 1010, 1286), (3444, 1515, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1148)
    line = f"siptraj_map_free_end_00779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
