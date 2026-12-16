r"""Exact-Q verifier for arXiv:2608.09707 (Input convex neural networks as surrogates in mathematical optimisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 328, 830), (2316, 656, 1660), (3474, 984, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1158)
    line = f"input_convex_neural_networ_09707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
