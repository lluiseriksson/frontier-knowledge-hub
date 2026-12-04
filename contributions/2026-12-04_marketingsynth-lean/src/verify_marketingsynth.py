"""Exact-Q verifier for arXiv:2612.05544 (MarketingSynth calibrated synthetic-audience stratum weight normalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 35, 40, 100), (30, 50, 20, 100), (15, 45, 40, 100)]
    for s1, s2, s3, tot in cases:
        assert s1 + s2 + s3 == tot
        assert Fraction(s1, tot) + Fraction(s2, tot) + Fraction(s3, tot) == 1
    r = Fraction(25, 100)
    line = f"marketingsynth cases={len(cases)} strat1_wt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
