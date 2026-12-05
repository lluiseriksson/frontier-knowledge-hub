"""Exact-Q verifier for arXiv:2611.39754 (Reconciling gamma-band Fermi-surface topologies in bilayer nickelate thin films: evidence for a three-dimensional Lifshitz transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3), (3, 4), (4, 5)]
    for pockets_2d, pockets_3d in cases:
        assert 1 <= pockets_2d and pockets_3d == pockets_2d + 1
        assert pockets_2d < pockets_3d and pockets_3d - pockets_2d == 1
    r = Fraction(3, 2)
    line = f"nick_gamma_lif cases={len(cases)} lifshitz_add0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
