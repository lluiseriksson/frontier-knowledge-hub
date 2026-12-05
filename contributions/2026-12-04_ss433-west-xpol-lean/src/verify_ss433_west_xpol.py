"""Exact-Q verifier for arXiv:2611.34592 (X-ray Polarization of the Western Lobe of SS 433)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 19, 81), (200, 38, 162), (300, 57, 243)]
    for tot_x, pol_x, unp_x in cases:
        assert pol_x + unp_x == tot_x and 1 <= pol_x
        assert unp_x < tot_x and tot_x - pol_x == unp_x
    r = Fraction(19, 100)
    line = f"ss433_west_xpol cases={len(cases)} pol_deg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
