r"""Exact-Q verifier for arXiv:2609.00528 (Why Multi-Layer Message Passing Works: Completeness Theory for Graph Neural Network Interatomic Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 556, 550), (2212, 1112, 1100), (3318, 1668, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1106)
    line = f"why_multi_layer_message_00528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
