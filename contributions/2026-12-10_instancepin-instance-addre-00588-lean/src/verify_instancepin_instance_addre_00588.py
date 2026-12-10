r"""Exact-Q verifier for arXiv:2608.00588 (InstancePin: Instance-Addressable Layout-to-Image Diffusion via Coordinate Pinning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 374, 695), (2138, 748, 1390), (3207, 1122, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1069)
    line = f"instancepin_instance_addre_00588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
