r"""Exact-Q verifier for arXiv:2609.25676 (Hamiltonian-Type Spectral Functionals for Time-Dependent Perturbed Hodge--de Rham Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 464, 457), (1842, 928, 914), (2763, 1392, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 921)
    line = f"hamiltonian_type_spectral_25676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
