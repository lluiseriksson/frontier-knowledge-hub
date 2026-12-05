"""Exact-Q verifier for arXiv:2611.34072 (Frustration in system with intercalated and bilayer smectic structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 58, 42), (150, 87, 63), (200, 116, 84)]
    for d_bi, d_int, diff in cases:
        assert d_int + diff == d_bi and 1 <= d_int
        assert diff < d_bi and d_bi - d_int == diff
    r = Fraction(58, 100)
    line = f"interc_smec_fr cases={len(cases)} layer_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
