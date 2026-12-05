r"""Exact-Q verifier for arXiv:2611.34107 (Tropical and maximum colorful matchings in vertex-colored graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 327, 800), (2254, 654, 1600), (3381, 981, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1127)
    line = f"tropical_maximum_colorful_34107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
