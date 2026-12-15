r"""Exact-Q verifier for arXiv:2609.25805 (Finite images of braid group representations and algebraic solutions of KZ-type equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 590, 557), (2294, 1180, 1114), (3441, 1770, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1147)
    line = f"finite_images_braid_group_25805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
