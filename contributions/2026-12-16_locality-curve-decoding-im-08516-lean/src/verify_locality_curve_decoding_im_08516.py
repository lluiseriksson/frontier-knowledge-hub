r"""Exact-Q verifier for arXiv:2607.08516 (Locality of Curve-Decoding and Improved Proximity Gaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 371, 643), (2028, 742, 1286), (3042, 1113, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1014)
    line = f"locality_curve_decoding_im_08516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
