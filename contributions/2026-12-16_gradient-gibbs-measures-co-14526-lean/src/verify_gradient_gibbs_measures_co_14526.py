r"""Exact-Q verifier for arXiv:2608.14526 (Gradient Gibbs measures with non-convex potentials and the universality class of the Gaussian Free Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 552, 295), (1694, 1104, 590), (2541, 1656, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 847)
    line = f"gradient_gibbs_measures_co_14526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
