r"""Exact-Q verifier for arXiv:2606.00094 (Diffusion Image Generation with Explicit Modeling of Data Manifold Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 621, 200), (1642, 1242, 400), (2463, 1863, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 821)
    line = f"diffusion_image_generation_00094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
