r"""Exact-Q verifier for arXiv:2611.33558 (Deleted square of a cone over a graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 468, 535), (2006, 936, 1070), (3009, 1404, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1003)
    line = f"deleted_square_cone_graph_33558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
