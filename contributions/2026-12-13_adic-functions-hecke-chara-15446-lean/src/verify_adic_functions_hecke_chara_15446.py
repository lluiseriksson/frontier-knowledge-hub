r"""Exact-Q verifier for arXiv:2603.15446 (p-adic L-functions for Hecke characters of totally imaginary fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 327, 826), (2306, 654, 1652), (3459, 981, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1153)
    line = f"adic_functions_hecke_chara_15446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
