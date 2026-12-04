"""Exact-Q verifier for arXiv:2612.01480 (DStyle acoustic gain-scaling SNR invariance)."""
import hashlib
from fractions import Fraction

def main():
    s, n = Fraction(7, 2), Fraction(3, 4)
    snr0 = (s * s) / (n * n)
    for g in [Fraction(2, 1), Fraction(5, 3), Fraction(10, 1)]:
        assert ((g * s) ** 2) / ((g * n) ** 2) == snr0
    line = f"snr0={snr0} gain_invariant=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
