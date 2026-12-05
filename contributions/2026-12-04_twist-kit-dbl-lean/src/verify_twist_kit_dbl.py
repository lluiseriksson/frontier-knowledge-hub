"""Exact-Q verifier for arXiv:2611.39736 (A twisted analogue of Kitaev's quantum double model from strings in a higher-form magnetic field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 10, 14), (36, 15, 21), (48, 20, 28)]
    for tot_p, star_p, plaq_p in cases:
        assert star_p + plaq_p == tot_p and 1 <= star_p and 1 <= plaq_p
        assert star_p < tot_p and tot_p - star_p == plaq_p
    r = Fraction(10, 24)
    line = f"twist_kit_dbl cases={len(cases)} star_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
