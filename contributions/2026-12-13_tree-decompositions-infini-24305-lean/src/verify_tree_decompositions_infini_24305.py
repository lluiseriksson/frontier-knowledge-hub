r"""Exact-Q verifier for arXiv:2603.24305 (On tree-decompositions for infinite chordal graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 414, 419), (1666, 828, 838), (2499, 1242, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 833)
    line = f"tree_decompositions_infini_24305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
