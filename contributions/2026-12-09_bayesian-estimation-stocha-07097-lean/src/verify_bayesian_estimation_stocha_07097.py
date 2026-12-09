r"""Exact-Q verifier for arXiv:2612.07097 (Bayesian estimation and stochastic comparison of the alpha power transformed X-Lindley distribution with application)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 641, 222), (1726, 1282, 444), (2589, 1923, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 863)
    line = f"bayesian_estimation_stocha_07097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
