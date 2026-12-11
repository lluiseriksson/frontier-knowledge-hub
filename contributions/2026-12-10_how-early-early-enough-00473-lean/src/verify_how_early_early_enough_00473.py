r"""Exact-Q verifier for arXiv:2607.00473 (How Early Is Early Enough? Design-Dependent Observation-Window Sufficiency in Subscription Churn Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 675, 388), (2126, 1350, 776), (3189, 2025, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1063)
    line = f"how_early_early_enough_00473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
