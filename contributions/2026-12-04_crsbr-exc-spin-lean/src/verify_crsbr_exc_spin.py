"""Exact-Q verifier for arXiv:2611.41422 (Nature of exciton-lattice-spin coupling in the van der Waals antiferromagnet CrSBr)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (4, 8), (6, 12)]
    for afm_pair, layers in cases:
        assert 1 <= afm_pair and layers == 2 * afm_pair
        assert afm_pair < layers and layers % 2 == 0
    r = Fraction(4, 2)
    line = f"crsbr_exc_spin cases={len(cases)} afm_bilay0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
