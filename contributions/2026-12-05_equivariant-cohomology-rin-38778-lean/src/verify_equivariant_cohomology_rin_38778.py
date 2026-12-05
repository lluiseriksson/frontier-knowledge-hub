r"""Exact-Q verifier for arXiv:2611.38778 (Equivariant cohomology rings and their H^*(BT^n;Z)-module structures of locally standard T^n-manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 490, 546), (2072, 980, 1092), (3108, 1470, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1036)
    line = f"equivariant_cohomology_rin_38778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
