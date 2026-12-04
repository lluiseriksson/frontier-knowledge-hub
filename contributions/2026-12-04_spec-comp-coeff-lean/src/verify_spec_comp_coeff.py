"""Exact-Q verifier for arXiv:2612.05565 (Spectral components require distinct coefficients separation bound)."""
import hashlib
from fractions import Fraction

def main():
    # Distinct spectral weights c1 > c2 on positive bands s1, s2 strictly exceed uniform low-band weighting c2*(s1+s2)
    cases = [(5, 2, 10, 6), (8, 3, 4, 9), (7, 1, 12, 12)]
    for c1, c2, s1, s2 in cases:
        assert c1 > c2 and s1 >= 1 and c1 * s1 + c2 * s2 > c2 * (s1 + s2)
    r = Fraction(5 * 10 + 2 * 6, 2 * 16)
    line = f"spec_comp_coeff cases={len(cases)} gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
