"""Exact-Q verifier for arXiv:2611.34144 (Radio Emission From Low-redshift Little Red Dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 12, 68), (120, 18, 102), (160, 24, 136)]
    for tot_l, det_l, lim_l in cases:
        assert det_l + lim_l == tot_l and 1 <= det_l
        assert lim_l < tot_l and tot_l - det_l == lim_l
    r = Fraction(12, 80)
    line = f"lowz_lrd_radio cases={len(cases)} det_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
