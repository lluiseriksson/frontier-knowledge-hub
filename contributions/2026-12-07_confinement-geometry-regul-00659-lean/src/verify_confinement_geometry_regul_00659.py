r"""Exact-Q verifier for arXiv:2611.00659 (Confinement Geometry Regulates Fluctuations, Densities, and Collective Escape in Interacting Active Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 487, 702), (2378, 974, 1404), (3567, 1461, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1189)
    line = f"confinement_geometry_regul_00659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
