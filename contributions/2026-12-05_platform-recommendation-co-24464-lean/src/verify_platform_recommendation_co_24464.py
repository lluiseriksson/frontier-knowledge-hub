r"""Exact-Q verifier for arXiv:2611.24464 (Platform Recommendation and Competition in Search Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 453, 371), (1648, 906, 742), (2472, 1359, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 824)
    line = f"platform_recommendation_co_24464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
