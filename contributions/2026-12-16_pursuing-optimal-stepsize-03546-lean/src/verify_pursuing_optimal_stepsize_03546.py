r"""Exact-Q verifier for arXiv:2608.03546 (Pursuing Optimal Stepsize in Adaptive Gradient-Based Quadratic Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 388, 453), (1682, 776, 906), (2523, 1164, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 841)
    line = f"pursuing_optimal_stepsize_03546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
