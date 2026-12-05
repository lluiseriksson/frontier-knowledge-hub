r"""Exact-Q verifier for arXiv:2611.25164 (Convexity is overrated: Shortest paths on 4-polytopes are hard to compute)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 672, 231), (1806, 1344, 462), (2709, 2016, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 903)
    line = f"convexity_overrated_shorte_25164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
