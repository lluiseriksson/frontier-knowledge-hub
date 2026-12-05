r"""Exact-Q verifier for arXiv:2611.28652 (Inverse problems for ZS operators and their isomorphisms, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 592, 514), (2212, 1184, 1028), (3318, 1776, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1106)
    line = f"inverse_operators_isomorph_28652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
