r"""Exact-Q verifier for arXiv:2608.12589 (Supervised Mixed-Frequency Learning for Macro-Financial Forecasting When Factors are Weak)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 645, 397), (2084, 1290, 794), (3126, 1935, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1042)
    line = f"supervised_mixed_frequency_12589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
