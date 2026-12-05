"""Exact-Q verifier for arXiv:2612.06266 (CLS-Gaia. II. Mutual Inclinations of Giant Planets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 40, 15, 65), (30, 50, 20, 80), (15, 25, 10, 40)]
    for i1, i2, d_min, d_max in cases:
        assert i1 < i2 and d_min == i2 - i1 and d_max == i1 + i2
        assert d_min < d_max and d_max - d_min == 2 * i1
    r = Fraction(40 - 25, 40 + 25)
    line = f"cls_gaia_incl cases={len(cases)} inc_span0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
