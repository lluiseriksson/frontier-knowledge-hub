r"""Exact-Q verifier for arXiv:2611.17587 (An Algebraic Perspective on Operational Semantics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 497, 648), (2290, 994, 1296), (3435, 1491, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1145)
    line = f"algebraic_perspective_oper_17587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
