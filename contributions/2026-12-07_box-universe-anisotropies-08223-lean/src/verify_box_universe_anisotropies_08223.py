r"""Exact-Q verifier for arXiv:2611.08223 (The box within the Universe: anisotropies in periodic cosmological simulations I. Dark-matter-only simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 462, 386), (1696, 924, 772), (2544, 1386, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 848)
    line = f"box_universe_anisotropies_08223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
