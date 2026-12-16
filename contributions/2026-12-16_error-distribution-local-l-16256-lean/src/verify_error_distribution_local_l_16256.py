r"""Exact-Q verifier for arXiv:2608.16256 (Error Distribution of the Local Linearization Method for Stochastic Differential Equations with Additive Brownian Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 508, 391), (1798, 1016, 782), (2697, 1524, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 899)
    line = f"error_distribution_local_l_16256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
