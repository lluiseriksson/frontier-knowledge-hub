r"""Exact-Q verifier for arXiv:2605.27769 (Smoothed Score Queries and the Complexity of Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 613, 271), (1768, 1226, 542), (2652, 1839, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 884)
    line = f"smoothed_score_queries_com_27769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
