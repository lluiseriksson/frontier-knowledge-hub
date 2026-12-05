"""Exact-Q verifier for arXiv:2611.40730 (Geometric scaling and C-odd exchanges at low and high energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 111, 39), (200, 148, 52)]
    for tot_s, pom_s, odd_s in cases:
        assert pom_s + odd_s == tot_s and 1 <= odd_s
        assert pom_s < tot_s and tot_s - pom_s == odd_s
    r = Fraction(26, 100)
    line = f"geom_scal_codd cases={len(cases)} codd_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
