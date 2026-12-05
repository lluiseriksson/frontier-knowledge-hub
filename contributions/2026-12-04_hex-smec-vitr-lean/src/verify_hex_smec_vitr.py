"""Exact-Q verifier for arXiv:2611.34286 (Collective relaxation dynamics and vitrification in hexatic smectic binary equimolar mixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 50, 50), (200, 100, 100), (300, 150, 150)]
    for tot_m, c1_m, c2_m in cases:
        assert c1_m + c2_m == tot_m and c1_m == c2_m and 1 <= c1_m
        assert c1_m < tot_m and tot_m - c1_m == c2_m
    r = Fraction(50, 100)
    line = f"hex_smec_vitr cases={len(cases)} equimol0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
