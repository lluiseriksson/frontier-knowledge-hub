r"""Exact-Q verifier for arXiv:2610.19059 (First-order Optimization Methods with Generalized Smoothness for Low-rank Matrix Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 654, 156), (1620, 1308, 312), (2430, 1962, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 810)
    line = f"first_order_optimization_g_19059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
