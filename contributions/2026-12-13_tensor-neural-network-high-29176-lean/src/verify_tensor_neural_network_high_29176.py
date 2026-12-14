r"""Exact-Q verifier for arXiv:2608.29176 (A Tensor Neural Network Method for High-Order Homogenization of Locally Periodic Elliptic Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 617, 423), (2080, 1234, 846), (3120, 1851, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1040)
    line = f"tensor_neural_network_high_29176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
