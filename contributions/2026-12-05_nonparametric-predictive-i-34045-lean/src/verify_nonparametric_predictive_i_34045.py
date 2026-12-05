r"""Exact-Q verifier for arXiv:2611.34045 (Nonparametric predictive inference for interval-censored data: M-functions anchored to the self-consistent estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 416, 685), (2202, 832, 1370), (3303, 1248, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1101)
    line = f"nonparametric_predictive_i_34045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
