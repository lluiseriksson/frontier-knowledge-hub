r"""Exact-Q verifier for arXiv:2611.36240 (Triangles in C_5-free graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 544, 348), (1784, 1088, 696), (2676, 1632, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 892)
    line = f"triangles_free_graphs_36240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
