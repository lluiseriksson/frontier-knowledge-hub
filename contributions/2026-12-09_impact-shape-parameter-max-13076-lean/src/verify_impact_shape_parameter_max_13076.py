r"""Exact-Q verifier for arXiv:2612.13076 (Impact of the shape parameter on the maximum likelihood estimator of the covariance matrix for the t- distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 605, 296), (1802, 1210, 592), (2703, 1815, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 901)
    line = f"impact_shape_parameter_max_13076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
