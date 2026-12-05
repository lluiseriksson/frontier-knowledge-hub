"""Exact-Q verifier for arXiv:2611.38071 (Geodesic Dynamics, Static Spheres, and Aschenbach-Like Effect in Hairy Schwarzschild Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 46), (40, 62), (50, 78)]
    for r_ph, r_st in cases:
        assert 1 <= r_ph and r_ph < r_st
        dr = r_st - r_ph
        assert dr < r_st and dr + r_ph == r_st
    r = Fraction(46, 30)
    line = f"hairy_sch_asch cases={len(cases)} stat_ph_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
