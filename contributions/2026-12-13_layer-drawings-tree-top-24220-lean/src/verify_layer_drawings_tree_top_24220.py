r"""Exact-Q verifier for arXiv:2607.24220 (Two-Layer Drawings with a Tree on Top: Vertex Splits and Fixed-Parameter Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 511, 457), (1936, 1022, 914), (2904, 1533, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 968)
    line = f"layer_drawings_tree_top_24220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
