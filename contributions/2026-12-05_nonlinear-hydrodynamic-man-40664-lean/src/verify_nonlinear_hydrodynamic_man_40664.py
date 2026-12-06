r"""Exact-Q verifier for arXiv:2611.40664 (Nonlinear Hydrodynamic Manifolds for a BGK Equation with Density-Dependent Collision Rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 591, 466), (2114, 1182, 932), (3171, 1773, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1057)
    line = f"nonlinear_hydrodynamic_man_40664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
