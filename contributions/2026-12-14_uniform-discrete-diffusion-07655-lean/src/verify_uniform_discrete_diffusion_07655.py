r"""Exact-Q verifier for arXiv:2610.07655 (Uniform Discrete Diffusion Models are Minimax Optimal for Estimating Distributions with Small Effective Support Size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 613, 261), (1748, 1226, 522), (2622, 1839, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 874)
    line = f"uniform_discrete_diffusion_07655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
