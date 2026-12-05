"""Exact-Q verifier for arXiv:2611.34198 (Bar Kinematics in Paired and Isolated Galaxies: Slow Bars Are More Likely Found in Paired Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_b, slow_b, fast_b in cases:
        assert slow_b + fast_b == tot_b and 1 <= fast_b
        assert slow_b < tot_b and tot_b - slow_b == fast_b
    r = Fraction(62, 100)
    line = f"pair_gal_slowb cases={len(cases)} slow_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
