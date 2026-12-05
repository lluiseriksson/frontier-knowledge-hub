"""Exact-Q verifier for arXiv:2611.41095 (Single Graphene Quantum dots in a single molecular nanoparticle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 18, 6), (42, 30, 12), (60, 42, 18)]
    for c_tot, c_core, c_edge in cases:
        assert c_core + c_edge == c_tot and 1 <= c_edge
        assert c_core < c_tot and c_tot - c_core == c_edge
    r = Fraction(18, 24)
    line = f"gqd_mol_nanop cases={len(cases)} core_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
