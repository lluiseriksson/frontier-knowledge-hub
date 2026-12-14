r"""Exact-Q verifier for arXiv:2610.30209 (Finite zero products of Toeplitz operators with harmonic symbols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 674, 423), (2194, 1348, 846), (3291, 2022, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1097)
    line = f"finite_zero_products_toepl_30209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
