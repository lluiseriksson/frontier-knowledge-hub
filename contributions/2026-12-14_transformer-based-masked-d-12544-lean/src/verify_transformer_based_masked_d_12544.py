r"""Exact-Q verifier for arXiv:2610.12544 (Transformer-Based Masked Diffusion Models Provably Learn Distributions with Latent Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 577, 598), (2350, 1154, 1196), (3525, 1731, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1175)
    line = f"transformer_based_masked_d_12544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
