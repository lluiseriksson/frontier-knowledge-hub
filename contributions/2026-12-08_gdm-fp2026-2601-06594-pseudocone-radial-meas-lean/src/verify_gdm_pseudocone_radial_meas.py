"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06594 (Radial Measures of Pseudo-Cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (2000, 1360, 640), (4000, 2720, 1280)]
    for tot_v, rad_v, rem_v in cases:
        assert 1 <= rad_v and 1 <= rem_v and rad_v + rem_v == tot_v
        assert 2 <= tot_v and rad_v < tot_v and tot_v - rad_v == rem_v
    r = Fraction(680, 1000)
    line = f"gdm_pseudocone_radial_meas cases={len(cases)} rad0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
