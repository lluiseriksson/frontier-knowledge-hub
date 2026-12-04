"""Exact-Q verifier for nishioka97/minimum-area-translation-cover-proof (Duff's truncated square area < 1)."""
import hashlib
from fractions import Fraction

def main():
    s_lo = Fraction(173205, 100000)
    s_hi = Fraction(173206, 100000)
    assert s_lo * s_lo < 3 < s_hi * s_hi
    pi_lo = Fraction(314159, 100000)
    pi_hi = Fraction(314160, 100000)
    a_lo = pi_lo / 6 + 2 * s_lo - 3
    a_hi = pi_hi / 6 + 2 * s_hi - 3
    assert Fraction(9876, 10000) < a_lo < a_hi < Fraction(9878, 10000) < Fraction(1, 1)
    line = f"duff_area_bracket=({a_lo}, {a_hi}) strictly_lt_1=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
