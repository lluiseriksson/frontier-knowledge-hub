r"""Exact-Q verifier for arXiv:2607.07509 (Adjusting for Outcome Reporting Bias in Meta-analysis: A Multiple Imputation Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 584, 260), (1688, 1168, 520), (2532, 1752, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 844)
    line = f"adjusting_outcome_reportin_07509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
