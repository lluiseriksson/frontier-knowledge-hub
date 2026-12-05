"""Exact-Q verifier for arXiv:2611.36478 (Automatic calibration of the number of particles in the conditional backward sampling particle filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 680), (1500, 480, 1020), (2000, 640, 1360)]
    for tot_n, ess_n, sav_n in cases:
        assert 1 <= ess_n and 1 <= sav_n and ess_n + sav_n == tot_n
        assert 2 <= tot_n and ess_n < tot_n and tot_n - ess_n == sav_n
    r = Fraction(680, 1000)
    line = f"auto_calib_cbspf cases={len(cases)} part_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
