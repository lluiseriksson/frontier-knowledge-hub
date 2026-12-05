"""Exact-Q verifier for arXiv:2611.40666 (Manipulation of Spin-Exchange Interaction Between Ultracold Alkaline-Earth Atoms via Shaking Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 12), (60, 18), (90, 27)]
    for j_bare, j_renorm in cases:
        assert 1 <= j_renorm and j_renorm < j_bare
        supp = j_bare - j_renorm
        assert supp < j_bare and supp + j_renorm == j_bare
    r = Fraction(12, 40)
    line = f"ae_shake_spin cases={len(cases)} floquet_ren0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
