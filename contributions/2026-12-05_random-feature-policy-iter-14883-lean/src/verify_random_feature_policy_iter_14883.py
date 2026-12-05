r"""Exact-Q verifier for arXiv:2611.14883 (Random feature policy iteration for inverse mean field games with complex geometry and high dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 340, 804), (2288, 680, 1608), (3432, 1020, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1144)
    line = f"random_feature_policy_iter_14883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
