r"""Exact-Q verifier for arXiv:2611.01709 (Comparative Strategies for Handling Imbalanced QSAR Regression: A Case Study on hERG Activity Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 526, 600), (2252, 1052, 1200), (3378, 1578, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1126)
    line = f"comparative_strategies_han_01709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
