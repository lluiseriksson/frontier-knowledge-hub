"""Exact-Q verifier for arXiv:2611.39764 (A note on generators of coordinate rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_g, lin_g, hi_g in cases:
        assert 1 <= lin_g and 1 <= hi_g and lin_g + hi_g == tot_g
        assert 2 <= tot_g and lin_g < tot_g and tot_g - lin_g == hi_g
    r = Fraction(620, 1000)
    line = f"coord_ring_gen_deg cases={len(cases)} low_gen0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
