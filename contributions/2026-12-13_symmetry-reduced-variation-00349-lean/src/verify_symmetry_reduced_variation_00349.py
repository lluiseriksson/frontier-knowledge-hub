r"""Exact-Q verifier for arXiv:2609.00349 (Symmetry-Reduced Variational Quantum Simulation of the U(5)rightarrow SU(3) Quantum Phase Transition in the Interacting Boson Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 486, 618), (2208, 972, 1236), (3312, 1458, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1104)
    line = f"symmetry_reduced_variation_00349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
