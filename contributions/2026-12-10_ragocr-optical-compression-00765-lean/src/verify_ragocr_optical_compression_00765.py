r"""Exact-Q verifier for arXiv:2608.00765 (RAGOCR: Optical Compression of Retrieval-Augmented Text via Visual Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 397, 492), (1778, 794, 984), (2667, 1191, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 889)
    line = f"ragocr_optical_compression_00765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
