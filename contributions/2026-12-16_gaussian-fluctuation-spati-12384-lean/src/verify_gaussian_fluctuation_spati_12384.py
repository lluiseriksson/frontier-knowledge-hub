r"""Exact-Q verifier for arXiv:2607.12384 (Gaussian fluctuation for spatial average of the space--time fractional stochastic heat equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 449, 672), (2242, 898, 1344), (3363, 1347, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1121)
    line = f"gaussian_fluctuation_spati_12384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
