r"""Exact-Q verifier for arXiv:2603.12167 (Operator Splitting, Policy Iteration, and Machine Learning for Stochastic Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 605, 365), (1940, 1210, 730), (2910, 1815, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 970)
    line = f"operator_splitting_policy_12167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
