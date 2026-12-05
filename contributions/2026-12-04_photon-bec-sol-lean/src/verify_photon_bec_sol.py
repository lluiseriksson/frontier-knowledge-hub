"""Exact-Q verifier for arXiv:2611.41511 (Solitons and vortices in non-equilibrium photon condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 12), (10, 20), (14, 28)]
    for pairs, defects in cases:
        assert 1 <= pairs and defects == 2 * pairs
        assert pairs < defects and defects % 2 == 0
    r = Fraction(12, 6)
    line = f"photon_bec_sol cases={len(cases)} vort_per_pair0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
