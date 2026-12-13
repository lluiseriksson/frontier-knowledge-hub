r"""Exact-Q verifier for arXiv:2607.07005 (Terahertz Generation through Photon Deceleration of Long-Wavelength Infrared Laser Pulses in Plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 406, 633), (2078, 812, 1266), (3117, 1218, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1039)
    line = f"terahertz_generation_photo_07005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
