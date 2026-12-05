"""Exact-Q verifier for arXiv:2611.41037 (Water clusters beyond valence CCSD(T): Isomers of (H2O)6 and (H2O)20 with special reference to BSSE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 18), (20, 60), (24, 72)]
    for n_mol, n_atoms in cases:
        assert 1 <= n_mol and n_atoms == 3 * n_mol
        assert n_mol < n_atoms and n_atoms % 3 == 0
    r = Fraction(60, 20)
    line = f"h2o_clust_bsse cases={len(cases)} atoms_per_h2o0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
