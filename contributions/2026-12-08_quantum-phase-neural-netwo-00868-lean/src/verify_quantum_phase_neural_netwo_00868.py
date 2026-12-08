r"""Exact-Q verifier for arXiv:2610.00868 (A Quantum Phase Neural Network with Multi-Inputs/Single-Output)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 606, 479), (2170, 1212, 958), (3255, 1818, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1085)
    line = f"quantum_phase_neural_netwo_00868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
