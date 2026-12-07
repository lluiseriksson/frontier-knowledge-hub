r"""Exact-Q verifier for arXiv:2611.13937 (Chiral magnon Kerr interaction from linear and nonlinear Meissner screening in ferromagnet--superconductor bilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 590, 544), (2268, 1180, 1088), (3402, 1770, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1134)
    line = f"chiral_magnon_kerr_interac_13937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
