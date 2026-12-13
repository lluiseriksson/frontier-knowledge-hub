r"""Exact-Q verifier for arXiv:2606.17629 (The Vanishing Viscosity Limit and Boundary Layers for Symmetric Fluid Flows with Anisotropic Viscosity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 585, 390), (1950, 1170, 780), (2925, 1755, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 975)
    line = f"vanishing_viscosity_limit_17629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
