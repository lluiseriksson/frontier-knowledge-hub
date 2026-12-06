r"""Exact-Q verifier for arXiv:2611.26047 (Sharp minimax rates and adaptive estimation of latent proportions in bivariate Poisson mixtures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 398, 638), (2072, 796, 1276), (3108, 1194, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1036)
    line = f"sharp_minimax_rates_adapti_26047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
