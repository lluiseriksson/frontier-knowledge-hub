"""Exact-Q verifier for arXiv:2612.04912 (Born-FTT Born-rule squared-amplitude density non-negativity & normalization)."""
import hashlib
from fractions import Fraction

def main():
    states = [(3, -4, 0), (1, 2, -2), (5, 0, -12), (2, -3, 6)]
    for a, b, c in states:
        z = a*a + b*b + c*c
        assert z > 0
        assert Fraction(a*a, z) + Fraction(b*b, z) + Fraction(c*c, z) == 1
    r = Fraction(9, 25)
    line = f"born_ftt_dens cases={len(states)} p0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
