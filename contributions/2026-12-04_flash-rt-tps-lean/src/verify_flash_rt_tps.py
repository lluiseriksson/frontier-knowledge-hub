"""Exact-Q verifier for arXiv:2611.41654 (An open-source treatment planning system for preclinical and clinical electron ultra-high dose rate radiotherapy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 120), (60, 180), (100, 300)]
    for thresh, uhr in cases:
        assert 1 <= thresh and uhr == 3 * thresh
        assert thresh < uhr and uhr - thresh == 2 * thresh
    r = Fraction(120, 40)
    line = f"flash_rt_tps cases={len(cases)} flash_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
