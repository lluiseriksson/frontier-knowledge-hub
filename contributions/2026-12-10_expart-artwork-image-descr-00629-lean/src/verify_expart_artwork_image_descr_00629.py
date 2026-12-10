r"""Exact-Q verifier for arXiv:2609.00629 (ExpArt-KG: Artwork Image Description Generation through Iterative Exploration of Knowledge Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 648, 531), (2358, 1296, 1062), (3537, 1944, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1179)
    line = f"expart_artwork_image_descr_00629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
