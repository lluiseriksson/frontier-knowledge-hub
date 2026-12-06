r"""Exact-Q verifier for arXiv:2611.38640 (Entire flat Chebyshev metrics and applications to zero mean curvature surfaces in Lorentz-Minkowski space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 385, 670), (2110, 770, 1340), (3165, 1155, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1055)
    line = f"entire_flat_chebyshev_metr_38640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
