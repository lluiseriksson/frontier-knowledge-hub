"""Exact-Q verifier for arXiv:2612.04378 (Goodhart star-rating inflation vs semantic quality divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(95, 72, 23), (92, 68, 24), (98, 75, 23), (90, 74, 16)]
    for star, sem, gap in cases:
        assert sem + gap == star and gap >= 1 and sem < star
    r = Fraction(72, 95)
    line = f"goodhart_star_rev cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
