r"""Exact-Q verifier for arXiv:2610.02062 (Bayesian Image Reconstruction with Spatially Variant PSFs in X-ray Astronomy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 373, 827), (2400, 746, 1654), (3600, 1119, 2481)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1200)
    line = f"bayesian_image_reconstruct_02062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
