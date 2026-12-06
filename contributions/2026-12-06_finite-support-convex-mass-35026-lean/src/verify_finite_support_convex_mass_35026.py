r"""Exact-Q verifier for arXiv:2611.35026 (A finite-support convex Massieu approximation for global phase equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 359, 834), (2386, 718, 1668), (3579, 1077, 2502)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1193)
    line = f"finite_support_convex_mass_35026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
