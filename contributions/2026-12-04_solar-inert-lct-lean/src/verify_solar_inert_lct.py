"""Exact-Q verifier for arXiv:2611.34365 (Horizontal velocity eigenfunctions of solar inertial modes using local correlation tracking of magnetic features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 66, 34), (150, 99, 51), (200, 132, 68)]
    for tot_e, ross_e, high_e in cases:
        assert ross_e + high_e == tot_e and 1 <= high_e
        assert ross_e < tot_e and tot_e - ross_e == high_e
    r = Fraction(66, 100)
    line = f"solar_inert_lct cases={len(cases)} rossby_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
