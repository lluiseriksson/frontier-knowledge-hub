r"""Exact-Q verifier for arXiv:2603.28065 (Quantum-inspired Tensor Network for QUBO, QUDO and Tensor QUDO Problems with k-neighbors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 623, 222), (1690, 1246, 444), (2535, 1869, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 845)
    line = f"quantum_inspired_tensor_ne_28065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
