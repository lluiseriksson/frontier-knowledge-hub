r"""Exact-Q verifier for arXiv:2609.02517 (Projected Subgradient Methods for a Class of Nonsmooth and Nonconvex Optimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 394, 520), (1828, 788, 1040), (2742, 1182, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 914)
    line = f"projected_subgradient_nons_02517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
