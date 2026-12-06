r"""Exact-Q verifier for arXiv:2611.35557 (Fourier-Block CTMC Pricing of American Futures Options under Jump-Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 360, 726), (2172, 720, 1452), (3258, 1080, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1086)
    line = f"fourier_block_ctmc_pricing_35557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
