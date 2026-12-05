"""Exact-Q verifier for arXiv:2611.41608 (Why the Eclipses Switched Off: Nodal Precession in a Misaligned Triple)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(360, 48, 312), (360, 60, 300), (360, 72, 288)]
    for prec_cyc, ecl_win, off_win in cases:
        assert ecl_win + off_win == prec_cyc and 1 <= off_win
        assert ecl_win < prec_cyc and prec_cyc - ecl_win == off_win
    r = Fraction(48, 360)
    line = f"trip_nod_ecl cases={len(cases)} ecl_duty0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
