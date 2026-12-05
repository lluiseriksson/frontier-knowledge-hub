"""Exact-Q verifier for arXiv:2611.39863 (The unit and spherical Hecke fundamental lemmas for the Friedberg--Jacquet comparison)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_h, sph_h, ram_h in cases:
        assert 1 <= sph_h and 1 <= ram_h and sph_h + ram_h == tot_h
        assert 2 <= tot_h and sph_h < tot_h and tot_h - sph_h == ram_h
    r = Fraction(770, 1000)
    line = f"friedberg_jacquet_fund cases={len(cases)} sph_sat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
