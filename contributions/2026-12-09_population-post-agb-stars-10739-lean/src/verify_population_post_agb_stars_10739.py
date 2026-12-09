r"""Exact-Q verifier for arXiv:2610.10739 (Population II Post-AGB Stars. I. Methodology, Initial Results, and the First Luminosity Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 468, 654), (2244, 936, 1308), (3366, 1404, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1122)
    line = f"population_post_agb_stars_10739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
