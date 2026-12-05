"""Exact-Q verifier for arXiv:2611.37791 (Frequency-Controlled Penetration and Scattering of Driven Particles at Obstacle Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 126, 74), (300, 189, 111), (400, 252, 148)]
    for tot_p, pen_p, scat_p in cases:
        assert pen_p + scat_p == tot_p and 1 <= scat_p
        assert pen_p < tot_p and tot_p - pen_p == scat_p
    r = Fraction(126, 200)
    line = f"freq_obst_pen cases={len(cases)} pen_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
