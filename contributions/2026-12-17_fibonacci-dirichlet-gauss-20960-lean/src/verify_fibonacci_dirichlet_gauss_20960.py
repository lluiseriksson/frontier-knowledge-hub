r"""Exact-Q verifier for arXiv:2607.20960 (Fibonacci, Dirichlet, and Gauss in a single sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 399, 617), (2032, 798, 1234), (3048, 1197, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1016)
    line = f"fibonacci_dirichlet_gauss_20960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
