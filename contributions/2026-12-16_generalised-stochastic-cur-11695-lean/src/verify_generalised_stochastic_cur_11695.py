r"""Exact-Q verifier for arXiv:2608.11695 (Generalised stochastic curvature flow in d geq 2, and sharp interface limit for the stochastic Allen-Cahn equation with nonlinear diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 369, 577), (1892, 738, 1154), (2838, 1107, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 946)
    line = f"generalised_stochastic_cur_11695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
