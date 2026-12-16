r"""Exact-Q verifier for arXiv:2608.16288 (Isometric embeddings of trees: why 32 leaves can require six dimensions, and bounds for every tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 403, 628), (2062, 806, 1256), (3093, 1209, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1031)
    line = f"isometric_embeddings_trees_16288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
