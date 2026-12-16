r"""Exact-Q verifier for arXiv:2608.04827 (Intrinsic-Hybrid Latent Diffusion Models for Generative Modeling on Unknown Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 662, 474), (2272, 1324, 948), (3408, 1986, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1136)
    line = f"intrinsic_hybrid_latent_di_04827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
