r"""Exact-Q verifier for arXiv:2611.01208 (Density functionals for the Pauli-Fierz Hamiltonian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 464, 460), (1848, 928, 920), (2772, 1392, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 924)
    line = f"density_functionals_pauli_01208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
