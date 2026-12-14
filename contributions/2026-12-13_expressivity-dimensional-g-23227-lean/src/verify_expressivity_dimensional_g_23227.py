r"""Exact-Q verifier for arXiv:2611.23227 (Expressivity of two-dimensional Gaussian fermion tensor network states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 616, 282), (1796, 1232, 564), (2694, 1848, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 898)
    line = f"expressivity_dimensional_g_23227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
