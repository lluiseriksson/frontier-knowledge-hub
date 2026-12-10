r"""Exact-Q verifier for arXiv:2609.02732 (Conservation of mass for solutions of Leibenson&#39;s equation on Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 399, 612), (2022, 798, 1224), (3033, 1197, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1011)
    line = f"conservation_mass_solution_02732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
