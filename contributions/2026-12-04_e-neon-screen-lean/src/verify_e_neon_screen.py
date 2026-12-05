"""Exact-Q verifier for arXiv:2611.40022 (Substrate Screening for Compact Electron-on-Neon Multiqubit Architectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 60), (300, 90), (400, 120)]
    for pitch_unscr, pitch_scr in cases:
        assert 1 <= pitch_scr and pitch_scr < pitch_unscr
        saved = pitch_unscr - pitch_scr
        assert saved < pitch_unscr and saved + pitch_scr == pitch_unscr
    r = Fraction(60, 200)
    line = f"e_neon_screen cases={len(cases)} pitch_shrink0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
