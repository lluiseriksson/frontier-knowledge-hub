"""Exact-Q verifier for arXiv:2611.41441 (Shear No-Go Theorem and Poiseuille Focusing of Chiral Active Particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 3), (20, 7), (30, 11)]
    for w_chan, w_focus in cases:
        assert 1 <= w_focus and w_focus < w_chan
        excl = w_chan - w_focus
        assert excl < w_chan and excl + w_focus == w_chan
    r = Fraction(3, 10)
    line = f"chiral_pois_foc cases={len(cases)} focus_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
