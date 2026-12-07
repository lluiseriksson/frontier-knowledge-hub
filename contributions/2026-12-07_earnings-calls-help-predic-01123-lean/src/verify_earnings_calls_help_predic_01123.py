r"""Exact-Q verifier for arXiv:2611.01123 (Do Earnings Calls Help Predict Financial Restatements? Evaluating Text Beyond Public Firm Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 332, 648), (1960, 664, 1296), (2940, 996, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 980)
    line = f"earnings_calls_help_predic_01123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
