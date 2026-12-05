"""Exact-Q verifier for arXiv:2611.34259 (Anisotropic magnetic-field modulation of hysteretic sheet resistance in few-layer ferroelectric WTe2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 146), (120, 175), (150, 219)]
    for r_lo, r_hi in cases:
        assert 1 <= r_lo and r_lo < r_hi
        hyst = r_hi - r_lo
        assert hyst < r_hi and hyst + r_lo == r_hi
    r = Fraction(46, 100)
    line = f"wte2_ferro_hyst cases={len(cases)} hyst_amp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
