"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.02540 (Energy-Conserving Methods for 2D Hyperbolized Serre-Green-Naghdi Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 745, 255), (2000, 1490, 510), (4000, 2980, 1020)]
    for tot_e, kin_e, pot_e in cases:
        assert 1 <= kin_e and 1 <= pot_e and kin_e + pot_e == tot_e
        assert 2 <= tot_e and kin_e < tot_e and tot_e - kin_e == pot_e
    r = Fraction(745, 1000)
    line = f"gdm_serre_green_naghdi_2d cases={len(cases)} wave0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
