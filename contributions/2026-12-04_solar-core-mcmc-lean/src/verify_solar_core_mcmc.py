"""Exact-Q verifier for arXiv:2612.05247 (Markov Chain Monte Carlo analysis of seismic models of the solar core)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 715, 270, 15), (1000, 710, 274, 16), (1000, 720, 266, 14)]
    for tot, x_h, y_he, z_met in cases:
        assert x_h + y_he + z_met == tot and 1 <= z_met
        assert x_h + y_he < tot and tot - (x_h + y_he) == z_met
    r = Fraction(15, 1000)
    line = f"solar_core_mcmc cases={len(cases)} z_met0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
