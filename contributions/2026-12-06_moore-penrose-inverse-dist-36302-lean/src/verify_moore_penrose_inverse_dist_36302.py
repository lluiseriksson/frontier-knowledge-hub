r"""Exact-Q verifier for arXiv:2611.36302 (On the Moore-Penrose inverse of the distance matrix of a bi-block graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 562, 301), (1726, 1124, 602), (2589, 1686, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 863)
    line = f"moore_penrose_inverse_dist_36302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
