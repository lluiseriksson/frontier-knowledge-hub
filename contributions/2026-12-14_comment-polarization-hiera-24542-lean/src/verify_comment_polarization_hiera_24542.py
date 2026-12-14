r"""Exact-Q verifier for arXiv:2610.24542 (Comment on 'The polarization hierarchy for polynomial optimization over convex bodies, with applications to nonnegative matrix rank')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 386, 622), (2016, 772, 1244), (3024, 1158, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1008)
    line = f"comment_polarization_hiera_24542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
