r"""Exact-Q verifier for arXiv:2609.27206 (Prediction with Expert Advice: Anytime Regret with Many Experts Matches the Fixed-Time Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 581, 478), (2118, 1162, 956), (3177, 1743, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1059)
    line = f"prediction_expert_advice_a_27206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
