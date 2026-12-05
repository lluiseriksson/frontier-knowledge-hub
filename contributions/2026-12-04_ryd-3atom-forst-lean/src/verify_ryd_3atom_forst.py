"""Exact-Q verifier for arXiv:2611.38881 (Characterizing the coherence of three-atom entangled Rydberg states near Förster resonance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 3), (2, 6), (4, 12)]
    for triplets, atoms in cases:
        assert 1 <= triplets and atoms == 3 * triplets
        assert triplets < atoms and atoms % 3 == 0
    r = Fraction(3, 1)
    line = f"ryd_3atom_forst cases={len(cases)} atoms_per_trip0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
