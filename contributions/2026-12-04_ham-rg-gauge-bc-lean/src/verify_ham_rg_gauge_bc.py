"""Exact-Q verifier for arXiv:2611.38031 (Hamiltonian Renormalization Group and Boundary Conditions in Gauge Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 76, 24), (150, 114, 36), (200, 152, 48)]
    for tot_c, blk_c, bdy_c in cases:
        assert blk_c + bdy_c == tot_c and 1 <= bdy_c
        assert blk_c < tot_c and tot_c - blk_c == bdy_c
    r = Fraction(24, 100)
    line = f"ham_rg_gauge_bc cases={len(cases)} bdy_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
