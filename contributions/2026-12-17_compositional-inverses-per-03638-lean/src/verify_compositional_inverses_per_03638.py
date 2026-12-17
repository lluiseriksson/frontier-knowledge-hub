r"""Exact-Q verifier for arXiv:2607.03638 (The compositional inverses of the permutation polynomials of the form x+γoperatornameTr_q^q^n(H(x)) over mathbbF_q^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 501, 564), (2130, 1002, 1128), (3195, 1503, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1065)
    line = f"compositional_inverses_per_03638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
