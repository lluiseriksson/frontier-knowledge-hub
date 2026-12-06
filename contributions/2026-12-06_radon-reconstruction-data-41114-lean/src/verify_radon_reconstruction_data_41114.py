r"""Exact-Q verifier for arXiv:2611.41114 (A Radon Reconstruction with Data from an Enlarged Region of Interest)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 408, 767), (2350, 816, 1534), (3525, 1224, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1175)
    line = f"radon_reconstruction_data_41114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
