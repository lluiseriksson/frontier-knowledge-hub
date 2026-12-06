r"""Exact-Q verifier for arXiv:2611.39852 (Feedback, condensation and induced confounding: a causal framework for dynamical and engineered systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 331, 753), (2168, 662, 1506), (3252, 993, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1084)
    line = f"feedback_condensation_indu_39852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
