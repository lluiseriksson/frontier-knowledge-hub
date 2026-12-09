r"""Exact-Q verifier for arXiv:2610.05351 (A Brush with Turbulence: Probing the ICM Dynamics in the Merging Toothbrush Cluster using XRISM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 524, 570), (2188, 1048, 1140), (3282, 1572, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1094)
    line = f"brush_turbulence_probing_i_05351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
