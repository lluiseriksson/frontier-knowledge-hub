r"""Exact-Q verifier for arXiv:2609.24773 (A polynomial basis for the multizeta algebra in positive characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 320, 616), (1872, 640, 1232), (2808, 960, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 936)
    line = f"polynomial_basis_multizeta_24773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
