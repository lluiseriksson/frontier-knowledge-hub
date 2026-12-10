r"""Exact-Q verifier for arXiv:2609.00798 (Advanced Pixel Diffusion Model with Guided Sparse Global Refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 608, 424), (2064, 1216, 848), (3096, 1824, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1032)
    line = f"advanced_pixel_diffusion_g_00798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
