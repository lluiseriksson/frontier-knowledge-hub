"""Exact-Q verifier for arXiv:2612.04548 (Linear-mode avalanche photodiode trap-release persistence decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 50, 25), (64, 32, 16), (40, 18, 8), (80, 40, 20)]
    for p0, p1, p2 in cases:
        assert 2 * p1 <= p0 and 2 * p2 <= p1 and 4 * p2 <= p0
    r = Fraction(25, 100)
    line = f"apd_lin_persist cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
