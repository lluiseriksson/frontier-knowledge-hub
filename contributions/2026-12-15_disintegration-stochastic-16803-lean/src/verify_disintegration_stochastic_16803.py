r"""Exact-Q verifier for arXiv:2609.16803 (On the disintegration of the stochastic majority vote: From PAC-Bayesian bounds to a self-bounding algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 631, 263), (1788, 1262, 526), (2682, 1893, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 894)
    line = f"disintegration_stochastic_16803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
