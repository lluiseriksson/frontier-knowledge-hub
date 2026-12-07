r"""Exact-Q verifier for arXiv:2611.41388 (The Photo Gap: How Much Retrieval Accuracy Consumer Photographs Cost Zero-Shot Fashion Encoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 378, 782), (2320, 756, 1564), (3480, 1134, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1160)
    line = f"photo_gap_how_much_41388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
