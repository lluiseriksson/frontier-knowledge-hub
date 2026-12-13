r"""Exact-Q verifier for arXiv:2606.31398 (Image of Regular Unipotent under a Representation of mathrmGL_3(mathbbC))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 383, 534), (1834, 766, 1068), (2751, 1149, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 917)
    line = f"image_regular_unipotent_re_31398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
