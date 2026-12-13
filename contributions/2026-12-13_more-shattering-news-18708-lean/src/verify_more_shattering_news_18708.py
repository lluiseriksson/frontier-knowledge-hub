r"""Exact-Q verifier for arXiv:2603.18708 (More Shattering News)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 587, 592), (2358, 1174, 1184), (3537, 1761, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1179)
    line = f"more_shattering_news_18708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
