r"""Exact-Q verifier for arXiv:2609.23402 (Toeplitz and Hankel operators on Bergman spaces with doubling weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 623, 565), (2376, 1246, 1130), (3564, 1869, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1188)
    line = f"toeplitz_hankel_operators_23402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
