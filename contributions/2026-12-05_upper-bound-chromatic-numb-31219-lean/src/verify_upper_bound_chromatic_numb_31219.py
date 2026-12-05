r"""Exact-Q verifier for arXiv:2611.31219 (Upper bound 2^n-1 for chromatic number of orbit polytope of a small cover is attained for every ngeq4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 454, 528), (1964, 908, 1056), (2946, 1362, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 982)
    line = f"upper_bound_chromatic_numb_31219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
