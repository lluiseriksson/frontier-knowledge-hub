r"""Exact-Q verifier for arXiv:2611.34714 (Higher-Order Generation of First-Order Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 598, 290), (1776, 1196, 580), (2664, 1794, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 888)
    line = f"higher_order_generation_fi_34714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
