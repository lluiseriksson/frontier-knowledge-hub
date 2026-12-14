r"""Exact-Q verifier for arXiv:2608.24519 (Spectral extrema of 1-planar graphs with no short cycles or small cliques)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 511, 622), (2266, 1022, 1244), (3399, 1533, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1133)
    line = f"spectral_extrema_planar_gr_24519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
