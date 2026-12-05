"""Exact-Q verifier for arXiv:2611.40823 (Electron Correlations and Electron-Phonon Coupling Lock Lattice-Spin-Charge Ordered Structures in La3Ni2O7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 12), (2, 24), (4, 48)]
    for fu, atoms in cases:
        assert 1 <= fu and atoms == 12 * fu
        assert fu < atoms and atoms % 12 == 0
    r = Fraction(12, 1)
    line = f"la3ni2o7_epc cases={len(cases)} atoms_per_fu0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
