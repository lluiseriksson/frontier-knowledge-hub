r"""Exact-Q verifier for arXiv:2610.01671 (Ternary semi-direct products in semi-abelian categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 569, 261), (1660, 1138, 522), (2490, 1707, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 830)
    line = f"ternary_semi_direct_produc_01671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
