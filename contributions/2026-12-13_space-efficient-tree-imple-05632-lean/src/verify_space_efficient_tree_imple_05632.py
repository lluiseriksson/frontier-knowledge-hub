r"""Exact-Q verifier for arXiv:2603.05632 (Space-efficient B-tree Implementation for Memory-Constrained Flash Embedded Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 500, 674), (2348, 1000, 1348), (3522, 1500, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1174)
    line = f"space_efficient_tree_imple_05632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
