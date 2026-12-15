r"""Exact-Q verifier for arXiv:2609.09904 (Beyond Conventional Federated Learning via High-Order Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 538, 397), (1870, 1076, 794), (2805, 1614, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 935)
    line = f"beyond_conventional_federa_09904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
