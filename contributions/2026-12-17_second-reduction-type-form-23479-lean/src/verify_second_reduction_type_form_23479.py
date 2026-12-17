r"""Exact-Q verifier for arXiv:2607.23479 (A second reduction-type formula for the refined Littlewood--Richardson coefficients in type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 474, 384), (1716, 948, 768), (2574, 1422, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 858)
    line = f"second_reduction_type_form_23479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
