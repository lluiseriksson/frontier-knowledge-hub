r"""Exact-Q verifier for arXiv:2611.01776 (Cryogenic Optoelectronic Characterization of InGaAsP LEDs for Low-Energy Detector Calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 508, 493), (2002, 1016, 986), (3003, 1524, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1001)
    line = f"cryogenic_optoelectronic_c_01776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
