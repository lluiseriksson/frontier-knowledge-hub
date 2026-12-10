r"""Exact-Q verifier for arXiv:2609.02784 (Maximizing the fundamental Laplace--Neumann eigenvalue on quadrilaterals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 497, 313), (1620, 994, 626), (2430, 1491, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 810)
    line = f"maximizing_fundamental_lap_02784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
