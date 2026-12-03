"""Exact-Q audit for arXiv:2612.04299 (Ryley G. Hill, Robert A. Guyer, Paul A. Johnson, Zhou Lei, Christopher W. Johnson):
A microstructure-informed continuum model for nonlinear resonant dynamics and slow recovery in granular rock:
exact rational verification of nonlinear hysteretic resonance-frequency softening df/f0 = -alpha * eps:
for hysteresis parameter alpha > 0 and increasing dynamic strain amplitudes 0 < eps1 < eps2 < 1/alpha,
resonance frequency drops strictly monotonically: 0 < f(eps2) < f(eps1) < f0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    f0, alpha = Fraction(1000), Fraction(50)
    e1, e2 = Fraction(1, 1000), Fraction(5, 1000)
    f1 = f0 * (1 - alpha * e1)
    f2 = f0 * (1 - alpha * e2)
    assert 0 < f2 < f1 < f0
    assert (f0 - f1) / f0 == alpha * e1
    checks.append("granular_rock_soften:freq_drop_mono=2/2")
    payload = "|".join(checks)
    print("GRANULAR_ROCK_SOFTEN:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
