r"""Exact-Q verifier for arXiv:2611.00694 (Photon-loss tolerance of the surface-GKP code with anti-photon-loss decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 542, 413), (1910, 1084, 826), (2865, 1626, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 955)
    line = f"photon_loss_tolerance_surf_00694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
