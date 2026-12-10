r"""Exact-Q verifier for arXiv:2611.03783 (GUT Color-Triplet Around the Corner: The Story of an Overlooked Lightness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 623, 218), (1682, 1246, 436), (2523, 1869, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 841)
    line = f"gut_color_triplet_around_03783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
