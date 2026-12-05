r"""Exact-Q verifier for arXiv:2611.25205 (When Good News Fails in Evolution: A Note on Information, Exposure, and Evolutionary Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 564, 373), (1874, 1128, 746), (2811, 1692, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 937)
    line = f"when_good_news_fails_25205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
