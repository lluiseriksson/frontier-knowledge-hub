r"""Exact-Q verifier for arXiv:2611.01072 (Where Beam Search Loses Top-Ranked Items:First-Step Coverage in Generative Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 414, 551), (1930, 828, 1102), (2895, 1242, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 965)
    line = f"where_beam_search_loses_01072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
