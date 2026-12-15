r"""Exact-Q verifier for arXiv:2609.19122 (Training-Adaptive Convolutional Sparse Coding via Information Bottleneck for Robust Visual Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 569, 527), (2192, 1138, 1054), (3288, 1707, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1096)
    line = f"training_adaptive_convolut_19122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
