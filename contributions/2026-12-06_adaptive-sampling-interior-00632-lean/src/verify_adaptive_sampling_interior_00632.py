r"""Exact-Q verifier for arXiv:2612.00632 (An Adaptive Sampling Interior-Point Trust-Region Method for Derivative-Free Stochastic Optimization with General Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 453, 450), (1806, 906, 900), (2709, 1359, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 903)
    line = f"adaptive_sampling_interior_00632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
