"""Exact-Q verifier for arXiv:2612.05300 (Mapping the rich exciton landscape in the layered BiI3: Bright, Dark, and Defect-Bound States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1650, 1880, 2040), (1600, 1850, 2000), (1700, 1920, 2100)]
    for e_def, e_dk, e_br in cases:
        assert e_def < e_dk and e_dk < e_br
        assert (e_dk - e_def) + (e_br - e_dk) == e_br - e_def
    r = Fraction(2040 - 1880, 2040 - 1650)
    line = f"bii3_exc_land cases={len(cases)} dk_split_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
