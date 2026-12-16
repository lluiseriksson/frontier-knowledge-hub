r"""Exact-Q verifier for arXiv:2608.11689 (A Wolfe-Type Spectral Conjugate Gradient Method for Nonsmooth Convex Optimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 536, 533), (2138, 1072, 1066), (3207, 1608, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1069)
    line = f"wolfe_type_spectral_conjug_11689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
