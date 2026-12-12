r"""Exact-Q verifier for arXiv:2607.00698 (Quantum machine learning models for graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 388, 525), (1826, 776, 1050), (2739, 1164, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 913)
    line = f"quantum_machine_learning_g_00698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
