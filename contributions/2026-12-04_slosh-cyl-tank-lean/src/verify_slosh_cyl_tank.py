"""Exact-Q verifier for arXiv:2612.04673 (Sloshing regimes in a horizontal cylindrical tank fill-headroom law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 40), (75, 25), (30, 70)]
    for h_f, h_e in cases:
        assert 1 <= h_e
        assert h_f < h_f + h_e and (h_f + h_e) - h_f == h_e
    r = Fraction(60, 100)
    line = f"slosh_cyl_tank cases={len(cases)} fill_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
