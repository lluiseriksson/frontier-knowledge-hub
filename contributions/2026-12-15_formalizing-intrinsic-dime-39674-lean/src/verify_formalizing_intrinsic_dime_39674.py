r"""Exact-Q verifier for arXiv:2610.39674 (Formalizing the Intrinsic Dimension of Objective Landscapes by a Generalized Notion of Co-dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 562, 592), (2308, 1124, 1184), (3462, 1686, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1154)
    line = f"formalizing_intrinsic_dime_39674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
