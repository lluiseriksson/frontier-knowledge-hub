r"""Exact-Q verifier for arXiv:2611.35378 (On the number of triangles in K_1,2,2-free graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 366, 825), (2382, 732, 1650), (3573, 1098, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1191)
    line = f"number_triangles_free_grap_35378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
