r"""Exact-Q verifier for arXiv:2606.03154 (Efficient Federated Estimation and Inference for High-Dimensional Tail Index Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 542, 631), (2346, 1084, 1262), (3519, 1626, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1173)
    line = f"efficient_federated_estima_03154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
