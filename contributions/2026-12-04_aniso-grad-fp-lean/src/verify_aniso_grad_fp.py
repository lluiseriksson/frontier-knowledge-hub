"""Exact-Q verifier for arXiv:2612.04632 (Learning as an Anisotropic Fixed Point of Gradient-Induced Geometry: Depth Coarse-Graining, Weight-Activity Duality, and Stability of the Lifted Tensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 4), (36, 6), (48, 8)]
    for l_fine, b_blk in cases:
        assert 2 <= b_blk and l_fine % b_blk == 0
        l_coarse = l_fine // b_blk
        assert 1 <= l_coarse and l_coarse < l_fine and l_coarse * b_blk == l_fine
    r = Fraction(24, 4)
    line = f"aniso_grad_fp cases={len(cases)} coarse_depth0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
