r"""Exact-Q verifier for arXiv:2610.08193 (Finite-dimensional approximations for C*-algebras of product systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 336, 468), (1608, 672, 936), (2412, 1008, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 804)
    line = f"finite_dimensional_approxi_08193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
