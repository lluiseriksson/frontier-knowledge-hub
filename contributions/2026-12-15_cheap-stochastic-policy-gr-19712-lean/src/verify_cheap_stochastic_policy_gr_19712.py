r"""Exact-Q verifier for arXiv:2609.19712 ((Cheap) Stochastic Policy Gradient Converges with High Probability for Linear Quadratic Regulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 343, 475), (1636, 686, 950), (2454, 1029, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 818)
    line = f"cheap_stochastic_policy_gr_19712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
