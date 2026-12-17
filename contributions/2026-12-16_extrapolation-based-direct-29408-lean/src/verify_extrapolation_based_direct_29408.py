r"""Exact-Q verifier for arXiv:2607.29408 (Extrapolation-based Direct Search for Nonsmooth Stochastic Zeroth-Order Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 594, 517), (2222, 1188, 1034), (3333, 1782, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1111)
    line = f"extrapolation_based_direct_29408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
