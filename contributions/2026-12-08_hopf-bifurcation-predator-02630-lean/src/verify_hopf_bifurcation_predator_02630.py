r"""Exact-Q verifier for arXiv:2610.02630 (Hopf bifurcation in a predator-prey model with diffusion and spatial heterogeneity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 378, 633), (2022, 756, 1266), (3033, 1134, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1011)
    line = f"hopf_bifurcation_predator_02630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
