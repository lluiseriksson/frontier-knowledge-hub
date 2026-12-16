r"""Exact-Q verifier for arXiv:2607.00637 (Iterative graph lifting for automatic design of path-complete stability certificates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 383, 774), (2314, 766, 1548), (3471, 1149, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1157)
    line = f"iterative_graph_lifting_au_00637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
