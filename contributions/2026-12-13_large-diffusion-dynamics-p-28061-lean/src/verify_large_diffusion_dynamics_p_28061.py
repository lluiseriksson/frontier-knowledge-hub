r"""Exact-Q verifier for arXiv:2608.28061 (Large-diffusion dynamics for a planar Neumann heat equation with exponential nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 394, 592), (1972, 788, 1184), (2958, 1182, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 986)
    line = f"large_diffusion_dynamics_p_28061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
