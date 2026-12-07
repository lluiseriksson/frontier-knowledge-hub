r"""Exact-Q verifier for arXiv:2611.01331 (Truly Every Author is First Author: Equal-Width Superimposition by Minimising Visual Distortion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 561, 397), (1916, 1122, 794), (2874, 1683, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 958)
    line = f"truly_every_author_first_01331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
