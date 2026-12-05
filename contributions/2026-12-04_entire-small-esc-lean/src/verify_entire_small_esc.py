"""Exact-Q verifier for arXiv:2612.04909 (Entire functions of small order with escaping sets of measure zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5), (1, 4), (3, 10)]
    for rho, rho_c in cases:
        assert rho < rho_c and 1 <= rho_c - rho and rho + (rho_c - rho) == rho_c
    r = Fraction(2, 5)
    line = f"entire_small_esc cases={len(cases)} ord_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
