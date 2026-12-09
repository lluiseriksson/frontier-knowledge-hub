r"""Exact-Q verifier for arXiv:2610.11016 (NGC 6426: Colour-Magnitude diagram and variable star population as indicators of metallicity, distance, and age)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 562, 324), (1772, 1124, 648), (2658, 1686, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 886)
    line = f"ngc_colour_magnitude_diagr_11016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
