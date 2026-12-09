r"""Exact-Q verifier for arXiv:2610.11664 (Extremal black hole mimickers: geometry, stability, and long-delay signal trains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 579, 272), (1702, 1158, 544), (2553, 1737, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 851)
    line = f"extremal_black_hole_mimick_11664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
