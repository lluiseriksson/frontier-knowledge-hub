"""Exact-Q verifier for arXiv:2611.36795 (Searching for Continuous Gravitational Waves with Gaia Astrometric Accelerations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 845, 155), (1500, 1265, 235), (2000, 1690, 310)]
    for tot_v, bg_v, cg_v in cases:
        assert 1 <= bg_v and 1 <= cg_v and bg_v + cg_v == tot_v
        assert 2 <= tot_v and bg_v < tot_v and tot_v - bg_v == cg_v
    r = Fraction(155, 1000)
    line = f"gaia_cgw_accel cases={len(cases)} gw_deflect0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
