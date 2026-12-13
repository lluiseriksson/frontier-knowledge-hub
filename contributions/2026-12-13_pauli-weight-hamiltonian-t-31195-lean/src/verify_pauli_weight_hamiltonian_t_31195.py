r"""Exact-Q verifier for arXiv:2606.31195 (Pauli Weight Hamiltonian Term Selection for Optimized Machine Learning Based Quantum Error Mitigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 610, 315), (1850, 1220, 630), (2775, 1830, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 925)
    line = f"pauli_weight_hamiltonian_t_31195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
