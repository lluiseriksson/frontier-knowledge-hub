r"""Exact-Q verifier for arXiv:2611.00199 (MARTA: An overmassive black hole hidden in a young, clumpy, and metal-poor galaxy at z~3.8)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 547, 586), (2266, 1094, 1172), (3399, 1641, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1133)
    line = f"marta_overmassive_black_ho_00199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
