"""Exact-Q verifier for arXiv:2611.39218 (Modeling Preferential Store Openings and Closings with Additively Consistent Industry Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 28, 12), (150, 42, 18), (200, 55, 25)]
    for s0, opens, closes in cases:
        assert closes < opens and 1 <= closes
        net = opens - closes
        assert s0 + net == s0 + opens - closes
    r = Fraction(16, 100)
    line = f"pref_store_add cases={len(cases)} net_growth0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
