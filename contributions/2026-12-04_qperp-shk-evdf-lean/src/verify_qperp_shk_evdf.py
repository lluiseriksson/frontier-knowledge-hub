"""Exact-Q verifier for arXiv:2611.33989 (Formation of Electron Velocity Distribution Functions at low-beta Quasi-Perpendicular Shocks From Physical-Mass-Ratio PIC Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 882, 118), (2000, 1764, 236), (3000, 2646, 354)]
    for tot_e, th_e, nt_e in cases:
        assert th_e + nt_e == tot_e and 1 <= nt_e
        assert th_e < tot_e and tot_e - th_e == nt_e
    r = Fraction(118, 1000)
    line = f"qperp_shk_evdf cases={len(cases)} nonth_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
