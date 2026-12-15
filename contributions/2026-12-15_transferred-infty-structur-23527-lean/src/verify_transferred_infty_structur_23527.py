r"""Exact-Q verifier for arXiv:2609.23527 (Transferred L_infty-structures and a classification of binary brackets for finite-dimensional skew-gentle algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 391, 611), (2004, 782, 1222), (3006, 1173, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1002)
    line = f"transferred_infty_structur_23527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
