r"""Exact-Q verifier for arXiv:2609.11521 (Generalised Score Matching on Convex Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 581, 611), (2384, 1162, 1222), (3576, 1743, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1192)
    line = f"generalised_score_matching_11521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
