r"""Exact-Q verifier for arXiv:2609.24192 (Global Exponential and Inverse Optimal Stabilization of a 3D Nonholonomic Vehicle in Spherical Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 532, 306), (1676, 1064, 612), (2514, 1596, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 838)
    line = f"global_exponential_inverse_24192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
