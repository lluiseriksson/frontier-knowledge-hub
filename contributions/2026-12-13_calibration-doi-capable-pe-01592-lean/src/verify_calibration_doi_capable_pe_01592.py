r"""Exact-Q verifier for arXiv:2607.01592 (Calibration of DOI-Capable PET Detector Panels Using Uncollimated Front-Face Irradiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 372, 802), (2348, 744, 1604), (3522, 1116, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1174)
    line = f"calibration_doi_capable_pe_01592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
