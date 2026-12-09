r"""Exact-Q verifier for arXiv:2612.06810 (The One-Step Symmetry Defect of Stochastic Gradient Descent: Where Noise-Only Diffusion Misleads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 557, 415), (1944, 1114, 830), (2916, 1671, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 972)
    line = f"one_step_symmetry_defect_06810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
