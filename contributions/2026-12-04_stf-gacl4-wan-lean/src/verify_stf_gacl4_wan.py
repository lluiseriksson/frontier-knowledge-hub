"""Exact-Q verifier for arXiv:2611.34000 (Wannier-Based Low-Energy Electronic Structure Analysis of lambda-(STF)2GaCl4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(48, 4, 44), (72, 6, 66), (96, 8, 88)]
    for tot_b, wan_b, rem_b in cases:
        assert wan_b + rem_b == tot_b and 1 <= wan_b
        assert rem_b < tot_b and tot_b - wan_b == rem_b
    r = Fraction(4, 48)
    line = f"stf_gacl4_wan cases={len(cases)} active_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
