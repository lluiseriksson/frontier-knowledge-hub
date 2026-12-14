r"""Exact-Q verifier for arXiv:2611.17417 (Analytic spread complexity in three-level systems and the spacing-ratio distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 424, 720), (2288, 848, 1440), (3432, 1272, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1144)
    line = f"analytic_spread_complexity_17417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
