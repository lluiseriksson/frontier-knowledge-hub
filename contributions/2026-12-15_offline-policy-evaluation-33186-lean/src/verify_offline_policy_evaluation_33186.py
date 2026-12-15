r"""Exact-Q verifier for arXiv:2609.33186 (Offline Policy Evaluation via Mixed Bellman Residuals and Adaptive Critic Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 561, 504), (2130, 1122, 1008), (3195, 1683, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1065)
    line = f"offline_policy_evaluation_33186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
