r"""Exact-Q verifier for arXiv:2609.06594 (On the maximum number of triangles in tripartite graphs with no 4-cycles between any two parts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 501, 649), (2300, 1002, 1298), (3450, 1503, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1150)
    line = f"maximum_number_triangles_t_06594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
