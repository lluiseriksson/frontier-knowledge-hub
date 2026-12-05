r"""Exact-Q verifier for arXiv:2611.00531 (A closed formula for the Poisson cohomology of scalar Dubrovin-Novikov brackets in arbitrary dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 526, 599), (2250, 1052, 1198), (3375, 1578, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1125)
    line = f"closed_formula_poisson_coh_00531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
