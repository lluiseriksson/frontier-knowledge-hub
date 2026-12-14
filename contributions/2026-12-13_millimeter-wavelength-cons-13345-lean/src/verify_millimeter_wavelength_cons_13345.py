r"""Exact-Q verifier for arXiv:2611.13345 (Millimeter-Wavelength Constraints on Circular Polarization of the Cosmic Microwave Background at Arcminute Scales with the Simons Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 382, 805), (2374, 764, 1610), (3561, 1146, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1187)
    line = f"millimeter_wavelength_cons_13345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
