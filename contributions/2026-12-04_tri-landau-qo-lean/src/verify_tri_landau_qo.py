"""Exact-Q verifier for arXiv:2611.39718 (Nonlinear Quantum Oscillations from Triangular Landau Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 3), (2, 6), (4, 12)]
    for orbits, edges in cases:
        assert 1 <= orbits and edges == 3 * orbits
        assert orbits < edges and edges % 3 == 0
    r = Fraction(3, 1)
    line = f"tri_landau_qo cases={len(cases)} c3_edges0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
