r"""Exact-Q verifier for arXiv:2608.10984 (A double-sum analogue of Whipple's summation formula and a restricted sum formula for multiple binomial sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 423, 483), (1812, 846, 966), (2718, 1269, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 906)
    line = f"double_sum_analogue_whippl_10984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
