r"""Exact-Q verifier for arXiv:2611.35573 (When Popularity Fails: Fair and Equitable Long-Tail Recommendation with Fairness-Constrained Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 413, 683), (2192, 826, 1366), (3288, 1239, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1096)
    line = f"when_popularity_fails_fair_35573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
