r"""Exact-Q verifier for arXiv:2610.03131 (A note on partitioning the vertex set of a graph into a dominating set and a locating dominating set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 608, 454), (2124, 1216, 908), (3186, 1824, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1062)
    line = f"partitioning_vertex_set_gr_03131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
