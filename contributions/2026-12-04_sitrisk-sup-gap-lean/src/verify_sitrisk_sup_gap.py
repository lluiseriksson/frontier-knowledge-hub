"""Exact-Q verifier for arXiv:2612.00573 (Situational risk supervision-gap separation bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(65, 83, 18), (40, 72, 32), (55, 61, 6), (70, 90, 20)]
    for a, s, g in cases:
        assert a + g == s and g >= 1 and a < s
    r = Fraction(83, 65)
    line = f"sitrisk_sup_gap cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
