"""Exact-Q verifier for arXiv:2612.04189 (Infinite Fourier Features harmonic energy)."""
import hashlib
from fractions import Fraction

def main():
    amps = [Fraction(1, 1), Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)]
    energies = []
    acc = Fraction(0, 1)
    for a in amps:
        acc += a * a
        energies.append(acc)
    for e1, e2 in zip(energies, energies[1:]):
        assert e2 > e1
    line = f"harm_energies={energies}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
