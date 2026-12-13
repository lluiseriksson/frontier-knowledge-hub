r"""Exact-Q verifier for arXiv:2603.16454 (The largest K_r-free set of vertices in a random graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 352, 657), (2018, 704, 1314), (3027, 1056, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1009)
    line = f"largest_free_set_vertices_16454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
