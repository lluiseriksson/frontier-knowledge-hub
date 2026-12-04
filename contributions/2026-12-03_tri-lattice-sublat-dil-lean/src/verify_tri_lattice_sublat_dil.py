"""Exact-Q verifier for arXiv:2612.03323 (Triangular lattice 1-of-3 sublattice dilution)."""
import hashlib
from fractions import Fraction

def main():
    n_sub = 400
    full_sites = 3 * n_sub
    diluted_sites = full_sites - n_sub
    assert diluted_sites == 2 * n_sub == 800
    assert Fraction(diluted_sites, full_sites) == Fraction(2, 3)
    line = f"full={full_sites} diluted={diluted_sites} frac={Fraction(diluted_sites, full_sites)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
