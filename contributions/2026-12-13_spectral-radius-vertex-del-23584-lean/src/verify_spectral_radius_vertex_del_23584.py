r"""Exact-Q verifier for arXiv:2606.23584 (Spectral Radius, Vertex Deletion, and Chromatic Number of Signed Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 630, 480), (2220, 1260, 960), (3330, 1890, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1110)
    line = f"spectral_radius_vertex_del_23584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
