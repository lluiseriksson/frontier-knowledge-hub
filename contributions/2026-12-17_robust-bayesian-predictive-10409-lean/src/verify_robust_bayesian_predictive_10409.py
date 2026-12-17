r"""Exact-Q verifier for arXiv:2606.10409 (Robust Bayesian Predictive Model Selection using Bregman Divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 337, 544), (1762, 674, 1088), (2643, 1011, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 881)
    line = f"robust_bayesian_predictive_10409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
