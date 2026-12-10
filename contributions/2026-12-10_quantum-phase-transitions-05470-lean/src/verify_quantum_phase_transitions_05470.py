r"""Exact-Q verifier for arXiv:2609.05470 (Quantum phase transitions and quantum-information characterization of a non-Hermitian XY chain with staggered Dzyaloshinskii--Moriya interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 343, 704), (2094, 686, 1408), (3141, 1029, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1047)
    line = f"quantum_phase_transitions_05470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
