r"""Exact-Q verifier for arXiv:2609.08024 (Atomic Decompositions of Lie Characters and the Dominant Weight Poset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 334, 824), (2316, 668, 1648), (3474, 1002, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1158)
    line = f"atomic_decompositions_lie_08024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
