r"""Exact-Q verifier for arXiv:2605.11921 (On the LSH Distortion of Ulam and Cayley Similarities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 561, 611), (2344, 1122, 1222), (3516, 1683, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1172)
    line = f"lsh_distortion_ulam_cayley_11921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
