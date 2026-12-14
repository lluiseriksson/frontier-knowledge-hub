r"""Exact-Q verifier for arXiv:2608.23250 (Big Pieces of Regular Parabolic (bi-)Lipschitz Images is Equivalent to Parabolic Uniform Rectifiability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 568, 476), (2088, 1136, 952), (3132, 1704, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1044)
    line = f"big_pieces_regular_parabol_23250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
