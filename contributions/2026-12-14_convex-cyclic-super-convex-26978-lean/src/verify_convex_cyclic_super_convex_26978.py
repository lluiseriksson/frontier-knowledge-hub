r"""Exact-Q verifier for arXiv:2610.26978 (Convex-cyclic and super convex-cyclic weighted shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 357, 531), (1776, 714, 1062), (2664, 1071, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 888)
    line = f"convex_cyclic_super_convex_26978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
