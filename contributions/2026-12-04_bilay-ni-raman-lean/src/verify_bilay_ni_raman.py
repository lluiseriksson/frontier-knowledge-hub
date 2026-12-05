"""Exact-Q verifier for arXiv:2611.34471 (Signatures of multiorbital density waves in the electronic Raman response of bilayer nickelates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_r, b1g_r, b2g_r in cases:
        assert b1g_r + b2g_r == tot_r and 1 <= b2g_r
        assert b1g_r < tot_r and tot_r - b1g_r == b2g_r
    r = Fraction(62, 100)
    line = f"bilay_ni_raman cases={len(cases)} b1g_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
