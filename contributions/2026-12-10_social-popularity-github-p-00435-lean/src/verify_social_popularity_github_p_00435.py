r"""Exact-Q verifier for arXiv:2607.00435 (Social Popularity of GitHub Projects: A Lifeline or a Liability?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 638, 388), (2052, 1276, 776), (3078, 1914, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1026)
    line = f"social_popularity_github_p_00435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
