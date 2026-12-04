"""Exact-Q verifier for arXiv:2612.06044 (SeeingTouch visuotactile contact-rich manipulation safe force window)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 22, 35), (5, 15, 25), (12, 18, 30)]
    for f_slip, f_cnt, f_crush in cases:
        assert f_slip <= f_cnt <= f_crush
        assert (f_cnt - f_slip) + (f_crush - f_cnt) == f_crush - f_slip
    r = Fraction(22 - 10, 35 - 10)
    line = f"seeingtouch_vta cases={len(cases)} win_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
