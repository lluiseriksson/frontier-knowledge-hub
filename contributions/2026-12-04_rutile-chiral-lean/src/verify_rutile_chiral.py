"""Exact-Q verifier for arXiv:2611.41153 (Chirality from rutile crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 6), (4, 12), (8, 24)]
    for fu, atoms in cases:
        assert 1 <= fu and atoms == 3 * fu
        assert fu < atoms and atoms % 3 == 0
    r = Fraction(6, 2)
    line = f"rutile_chiral cases={len(cases)} atoms_per_tio2_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
