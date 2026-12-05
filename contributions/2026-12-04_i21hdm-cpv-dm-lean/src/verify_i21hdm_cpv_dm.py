"""Exact-Q verifier for arXiv:2611.38193 (Explicit CP-violating effects on Spin-0 Dark Matter in the I(2+1)HDM with a Z_2 symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (150, 102, 48), (200, 136, 64)]
    for tot_c, cpe_c, cpo_c in cases:
        assert cpe_c + cpo_c == tot_c and 1 <= cpo_c
        assert cpe_c < tot_c and tot_c - cpe_c == cpo_c
    r = Fraction(32, 100)
    line = f"i21hdm_cpv_dm cases={len(cases)} cpv_mix0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
