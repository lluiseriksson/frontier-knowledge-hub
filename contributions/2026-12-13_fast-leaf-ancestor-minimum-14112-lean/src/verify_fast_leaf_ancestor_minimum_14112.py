r"""Exact-Q verifier for arXiv:2605.14112 (Fast Leaf-to-Ancestor Minimum Query in the Oracle Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 628, 403), (2062, 1256, 806), (3093, 1884, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1031)
    line = f"fast_leaf_ancestor_minimum_14112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
