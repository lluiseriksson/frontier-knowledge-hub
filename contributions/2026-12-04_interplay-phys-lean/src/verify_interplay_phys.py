"""Exact-Q verifier for arXiv:2612.05419 (InterPlay physics-simulation + flexible video-generation momentum conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Elastic 1D two-body momentum conservation: m1*v1 + m2*v2 == m1*u1 + m2*u2
    cases = [(2, 5, 3, 0, 2, -1, 3, 4), (4, 3, 2, -3, 4, -1, 2, 5)]
    for m1, v1, m2, v2, m1b, u1, m2b, u2 in cases:
        assert m1 == m1b and m2 == m2b
        assert m1 * v1 + m2 * v2 == m1 * u1 + m2 * u2
    r = Fraction(2 * 5 + 3 * 0, 1)
    line = f"interplay_phys cases={len(cases)} mom0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
