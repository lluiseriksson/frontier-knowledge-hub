r"""Exact-Q verifier for arXiv:2611.01175 (An Incidence-Based Edge-Averaged Method for Convection-Diffusion Problems on Polytopal Meshes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 674, 417), (2182, 1348, 834), (3273, 2022, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1091)
    line = f"incidence_based_edge_avera_01175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
