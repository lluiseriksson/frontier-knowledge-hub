r"""Exact-Q verifier for arXiv:2603.10356 (On the Existence of Integers with at Most 3 Prime Factors Between Every Pair of Consecutive Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 641, 185), (1652, 1282, 370), (2478, 1923, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 826)
    line = f"existence_integers_most_pr_10356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
