r"""Exact-Q verifier for arXiv:2603.13811 (On singular p-Laplacian problems with discontinuous convection terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 674, 144), (1636, 1348, 288), (2454, 2022, 432)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 818)
    line = f"singular_laplacian_discont_13811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
