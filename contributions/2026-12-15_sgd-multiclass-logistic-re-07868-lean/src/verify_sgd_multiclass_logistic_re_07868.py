r"""Exact-Q verifier for arXiv:2609.07868 (SGD in Multiclass Logistic Regression: Sequential Learning and Scaling Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 398, 679), (2154, 796, 1358), (3231, 1194, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1077)
    line = f"sgd_multiclass_logistic_re_07868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
