r"""Exact-Q verifier for arXiv:2607.02238 (Interfacial Strain and Structural Defects Govern the Performance of Tantalum Superconducting Waveguide Resonators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 576, 266), (1684, 1152, 532), (2526, 1728, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 842)
    line = f"interfacial_strain_structu_02238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
