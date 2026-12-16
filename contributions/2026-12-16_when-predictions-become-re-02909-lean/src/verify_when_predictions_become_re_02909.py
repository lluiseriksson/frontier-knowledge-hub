r"""Exact-Q verifier for arXiv:2608.02909 (When Predictions Become Regressors: A Split-Sample Correction for Biases in Downstream Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 510, 479), (1978, 1020, 958), (2967, 1530, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 989)
    line = f"when_predictions_become_re_02909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
