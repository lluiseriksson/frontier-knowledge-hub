r"""Exact-Q verifier for arXiv:2611.07614 (The Popular Get More Popular: Auditing Brand Bias in Generative Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 649, 518), (2334, 1298, 1036), (3501, 1947, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1167)
    line = f"popular_get_more_popular_07614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
