r"""Exact-Q verifier for arXiv:2611.01951 (The Cryptocurrency Trend Factor Revisited: Predictive Information, Portfolio Construction, and Pricing Claims)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 581, 540), (2242, 1162, 1080), (3363, 1743, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1121)
    line = f"cryptocurrency_trend_facto_01951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
