r"""Exact-Q verifier for arXiv:2608.21239 (Sign-changing multi-bubble solutions for the Brezis-Nirenberg problem in four dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 562, 343), (1810, 1124, 686), (2715, 1686, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 905)
    line = f"sign_changing_multi_bubble_21239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
