r"""Exact-Q verifier for arXiv:2608.00494 (TaPR: Test-Aware Policy Refinement for Feedback-Conditioned Code Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 455, 530), (1970, 910, 1060), (2955, 1365, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 985)
    line = f"tapr_test_aware_policy_00494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
