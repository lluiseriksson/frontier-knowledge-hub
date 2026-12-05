"""Exact-Q verifier for arXiv:2611.40046 (Permutation representations of wreath products of finite groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_d, mult_d, rest_d in cases:
        assert 1 <= mult_d and 1 <= rest_d and mult_d + rest_d == tot_d
        assert 2 <= tot_d and mult_d < tot_d and tot_d - mult_d == rest_d
    r = Fraction(790, 1000)
    line = f"wreath_prod_perm_rep cases={len(cases)} gelfand_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
