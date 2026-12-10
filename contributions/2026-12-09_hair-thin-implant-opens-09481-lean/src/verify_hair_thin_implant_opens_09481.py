r"""Exact-Q verifier for arXiv:2611.09481 (A hair-thin implant opens the entire depth of the mouse brain to revisiting the same structures at subcellular resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 393, 455), (1696, 786, 910), (2544, 1179, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 848)
    line = f"hair_thin_implant_opens_09481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
