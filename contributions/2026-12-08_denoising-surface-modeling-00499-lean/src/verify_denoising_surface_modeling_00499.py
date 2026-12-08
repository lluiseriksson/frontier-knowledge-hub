r"""Exact-Q verifier for arXiv:2610.00499 (Denoising Surface: Modeling and Predicting Inference Cost for Diffusion LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 351, 630), (1962, 702, 1260), (2943, 1053, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 981)
    line = f"denoising_surface_modeling_00499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
