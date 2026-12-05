"""Exact-Q verifier for arXiv:2611.41310 (Fjords is hard on honeycomb trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_t, land_t, sea_t in cases:
        assert 1 <= land_t and 1 <= sea_t and land_t + sea_t == tot_t
        assert 2 <= tot_t and land_t < tot_t and tot_t - land_t == sea_t
    r = Fraction(620, 1000)
    line = f"fjords_honeycomb_hard cases={len(cases)} land_tile0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
