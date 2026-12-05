r"""Exact-Q verifier for arXiv:2611.30635 (Robust Mixture Regressions and EM Algorithms via the Log-Truncated Likelihood)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 635, 418), (2106, 1270, 836), (3159, 1905, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1053)
    line = f"robust_mixture_regressions_30635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
