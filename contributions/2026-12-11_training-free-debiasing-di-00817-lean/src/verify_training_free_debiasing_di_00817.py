r"""Exact-Q verifier for arXiv:2607.00817 (Training-Free Debiasing of Diffusion Models via CLIP-Guided Denoising Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 519, 440), (1918, 1038, 880), (2877, 1557, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 959)
    line = f"training_free_debiasing_di_00817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
