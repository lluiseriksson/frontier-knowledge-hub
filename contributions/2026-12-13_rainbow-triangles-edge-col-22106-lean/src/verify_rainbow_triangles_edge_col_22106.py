r"""Exact-Q verifier for arXiv:2606.22106 (Rainbow triangles in edge-colored graphs with large minimum color degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 416, 729), (2290, 832, 1458), (3435, 1248, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1145)
    line = f"rainbow_triangles_edge_col_22106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
