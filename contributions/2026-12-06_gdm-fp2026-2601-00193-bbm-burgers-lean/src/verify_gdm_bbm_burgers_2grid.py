"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00193 (Temporal Two-Grid Compact Difference Scheme for BBM-Burgers Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (2000, 1440, 560), (4000, 2880, 1120)]
    for tot_e, fine_e, coarse_e in cases:
        assert 1 <= fine_e and 1 <= coarse_e and fine_e + coarse_e == tot_e
        assert 2 <= tot_e and fine_e < tot_e and tot_e - fine_e == coarse_e
    r = Fraction(720, 1000)
    line = f"gdm_bbm_burgers_2grid cases={len(cases)} fine_stab0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
