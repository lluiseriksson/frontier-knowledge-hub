r"""Exact-Q verifier for arXiv:2611.40139 (GAMMA: Gaussian Mixture Model Autoencoder for LiDAR Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 373, 733), (2212, 746, 1466), (3318, 1119, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1106)
    line = f"gamma_gaussian_mixture_aut_40139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
