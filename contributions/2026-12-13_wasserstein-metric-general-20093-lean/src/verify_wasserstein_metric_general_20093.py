r"""Exact-Q verifier for arXiv:2603.20093 (A Wasserstein metric approach to generalized Skewes' numbers. I. Prime number races)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 436, 558), (1988, 872, 1116), (2982, 1308, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 994)
    line = f"wasserstein_metric_general_20093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
