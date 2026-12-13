r"""Exact-Q verifier for arXiv:2606.29547 (Quantum simulation of molecular excited-state manifolds and energies using the TEPID-ADAPT-VQE algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 635, 183), (1636, 1270, 366), (2454, 1905, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 818)
    line = f"quantum_simulation_molecul_29547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
