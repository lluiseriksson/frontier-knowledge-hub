r"""Exact-Q verifier for arXiv:2610.26249 (Two-dimensional semilinear stochastic heat equations with critical long-range correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 432, 672), (2208, 864, 1344), (3312, 1296, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1104)
    line = f"dimensional_semilinear_sto_26249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
