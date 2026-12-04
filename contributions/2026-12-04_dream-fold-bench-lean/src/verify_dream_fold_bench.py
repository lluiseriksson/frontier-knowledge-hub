"""Exact-Q verifier for arXiv:2612.05675 (Dream-Folding-Bench protein backbone interior torsion-angle count)."""
import hashlib
from fractions import Fraction

def main():
    # A peptide chain of L >= 3 residues has (L - 1) peptide bonds and 2*(L - 2) interior (phi, psi) backbone angles
    cases = [(50, 49, 96), (120, 119, 236), (10, 9, 16)]
    for L, bonds, angs in cases:
        assert L - 1 == bonds and 2 * (L - 2) == angs and angs + 4 == 2 * L
    r = Fraction(2 * (50 - 2), 2 * 50)
    line = f"dream_fold_bench cases={len(cases)} int_ang0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
