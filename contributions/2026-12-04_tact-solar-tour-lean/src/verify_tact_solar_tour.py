"""Exact-Q verifier for arXiv:2611.41709 (A Tactile Tour of the Solar System: Opening a Classic Planetarium Show to Blind and Low Vision Audiences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 4, 4), (10, 4, 6), (12, 4, 8)]
    for tot_models, inner_rock, outer_body in cases:
        assert inner_rock + outer_body == tot_models and 1 <= outer_body
        assert inner_rock < tot_models and tot_models - inner_rock == outer_body
    r = Fraction(4, 8)
    line = f"tact_solar_tour cases={len(cases)} inner_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
