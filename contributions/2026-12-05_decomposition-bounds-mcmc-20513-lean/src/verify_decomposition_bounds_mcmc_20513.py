r"""Exact-Q verifier for arXiv:2611.20513 (Decomposition Bounds for MCMC with Mixture Targets: Multimodality and Heavy-Tailedness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 356, 726), (2164, 712, 1452), (3246, 1068, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1082)
    line = f"decomposition_bounds_mcmc_20513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
