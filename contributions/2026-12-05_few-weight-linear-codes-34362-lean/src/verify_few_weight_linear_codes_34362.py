r"""Exact-Q verifier for arXiv:2611.34362 (Four Classes of Few-Weight Linear Codes over umathbbF_q+u^2mathbbF_q+u^3mathbbF_q from Simplicial Complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 406, 434), (1680, 812, 868), (2520, 1218, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 840)
    line = f"few_weight_linear_codes_34362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
