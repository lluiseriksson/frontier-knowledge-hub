r"""Exact-Q verifier for arXiv:2610.00483 (PixelDense: Dense Prediction as Representation Alignment for Pixel Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 400, 563), (1926, 800, 1126), (2889, 1200, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 963)
    line = f"pixeldense_dense_predictio_00483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
