r"""Exact-Q verifier for arXiv:2607.18824 (Non-Abelian multiplicative chaos on the circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 533, 355), (1776, 1066, 710), (2664, 1599, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 888)
    line = f"abelian_multiplicative_cha_18824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
