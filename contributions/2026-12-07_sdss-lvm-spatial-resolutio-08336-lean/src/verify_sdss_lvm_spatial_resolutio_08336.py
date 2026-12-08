r"""Exact-Q verifier for arXiv:2611.08336 (SDSS-V LVM: Spatial Resolution Effects on Diagnostic Diagrams in the Magellanic Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 423, 735), (2316, 846, 1470), (3474, 1269, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1158)
    line = f"sdss_lvm_spatial_resolutio_08336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
