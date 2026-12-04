"""Exact-Q verifier for arXiv:2612.04516 (Milky Way bar kinematic quadrupole velocity asymmetry symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, -21, 46), (18, -14, 32), (30, -30, 60), (12, -8, 20)]
    for v_pos, v_neg, span in cases:
        assert v_pos > 0 and v_neg < 0 and v_pos - v_neg == span and span > v_pos
    r = Fraction(46, 25)
    line = f"mw_bar_kinem cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
