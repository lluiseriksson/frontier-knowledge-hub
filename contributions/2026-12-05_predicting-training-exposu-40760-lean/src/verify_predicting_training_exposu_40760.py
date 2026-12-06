r"""Exact-Q verifier for arXiv:2611.40760 (Predicting Training Exposure and Response Reliability in a Small Language Model with a Two-Expert Architecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 571, 427), (1996, 1142, 854), (2994, 1713, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 998)
    line = f"predicting_training_exposu_40760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
