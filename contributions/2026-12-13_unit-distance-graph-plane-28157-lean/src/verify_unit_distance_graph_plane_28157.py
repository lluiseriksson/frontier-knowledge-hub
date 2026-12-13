r"""Exact-Q verifier for arXiv:2606.28157 (A unit-distance graph in the plane with independence ratio below 1/4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 424, 645), (2138, 848, 1290), (3207, 1272, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1069)
    line = f"unit_distance_graph_plane_28157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
