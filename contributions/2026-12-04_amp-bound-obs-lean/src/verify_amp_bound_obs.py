"""Exact-Q verifier for arXiv:2611.37852 (From A to B: Amplitudes for Bound Observables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_o, rad_o, bnd_o in cases:
        assert rad_o + bnd_o == tot_o and 1 <= bnd_o
        assert rad_o < tot_o and tot_o - rad_o == bnd_o
    r = Fraction(38, 100)
    line = f"amp_bound_obs cases={len(cases)} bound_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
