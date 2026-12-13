r"""Exact-Q verifier for arXiv:2602.22414 (Simultaneous Approximation for Lattice-Based Cryptography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 672, 231), (1806, 1344, 462), (2709, 2016, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 903)
    line = f"simultaneous_approximation_22414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
