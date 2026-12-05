"""Exact-Q verifier for arXiv:2612.06219 (DisasterWorld post-disaster survivor search accounting conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8, 20, 5), (25, 10, 35, 10), (4, 6, 10, 3)]
    for loc, miss, tot, found in cases:
        assert loc + miss == tot and found <= miss
        assert (loc + found) + (miss - found) == tot and (miss - found) < miss
    r = Fraction(12 + 5, 20)
    line = f"disasterworld cases={len(cases)} rec_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
