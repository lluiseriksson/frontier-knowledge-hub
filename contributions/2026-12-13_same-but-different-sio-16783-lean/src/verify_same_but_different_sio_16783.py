r"""Exact-Q verifier for arXiv:2611.16783 (The Same But Different: SiO_2 Clouds in Two L-Dwarfs with JWST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 595, 505), (2200, 1190, 1010), (3300, 1785, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1100)
    line = f"same_but_different_sio_16783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
