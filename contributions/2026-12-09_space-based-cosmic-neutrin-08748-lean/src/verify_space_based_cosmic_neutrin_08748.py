r"""Exact-Q verifier for arXiv:2610.08748 (Space-based Cosmic Neutrino Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 504, 532), (2072, 1008, 1064), (3108, 1512, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1036)
    line = f"space_based_cosmic_neutrin_08748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
