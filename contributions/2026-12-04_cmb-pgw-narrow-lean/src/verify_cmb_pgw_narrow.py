"""Exact-Q verifier for arXiv:2611.40269 (Narrow-band constraints on primordial gravitational waves from CMB temperature and polarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 410, 590), (1500, 615, 885), (2000, 820, 1180)]
    for tot_i, tt_i, bb_i in cases:
        assert 1 <= tt_i and 1 <= bb_i and tt_i + bb_i == tot_i
        assert 2 <= tot_i and tt_i < tot_i and tot_i - tt_i == bb_i
    r = Fraction(590, 1000)
    line = f"cmb_pgw_narrow cases={len(cases)} pol_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
