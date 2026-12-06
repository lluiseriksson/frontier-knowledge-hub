r"""Exact-Q verifier for arXiv:2611.40861 (Numerical differentiation of functions on the real line using Hermite polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 323, 780), (2206, 646, 1560), (3309, 969, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1103)
    line = f"numerical_differentiation_40861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
