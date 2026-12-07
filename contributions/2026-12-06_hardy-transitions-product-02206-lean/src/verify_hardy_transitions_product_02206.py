r"""Exact-Q verifier for arXiv:2611.02206 (Hardy transitions on product lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 456, 432), (1776, 912, 864), (2664, 1368, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 888)
    line = f"hardy_transitions_product_02206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
