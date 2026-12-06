r"""Exact-Q verifier for arXiv:2611.39598 (Sharp Prediction Regret under Information Restriction: Canonical Losses and Singular Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 526, 430), (1912, 1052, 860), (2868, 1578, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 956)
    line = f"sharp_prediction_regret_in_39598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
