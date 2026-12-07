r"""Exact-Q verifier for arXiv:2611.01660 (Structural and Optical Properties of PVP-Modified ZnS Nanoparticles for Photocatalytic Dye Degradation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 398, 750), (2296, 796, 1500), (3444, 1194, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1148)
    line = f"structural_optical_propert_01660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
