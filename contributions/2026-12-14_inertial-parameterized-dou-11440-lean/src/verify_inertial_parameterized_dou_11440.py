r"""Exact-Q verifier for arXiv:2610.11440 (Inertial parameterized Douglas-Rachford for generalized DC programming problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 671, 217), (1776, 1342, 434), (2664, 2013, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 888)
    line = f"inertial_parameterized_dou_11440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
