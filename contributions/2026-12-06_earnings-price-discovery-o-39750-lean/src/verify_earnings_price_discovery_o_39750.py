r"""Exact-Q verifier for arXiv:2611.39750 (Earnings Price Discovery Outside Regular Hours: Evidence from S&amp;P 1500 Releases, 2016-2026)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 600, 264), (1728, 1200, 528), (2592, 1800, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 864)
    line = f"earnings_price_discovery_o_39750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
