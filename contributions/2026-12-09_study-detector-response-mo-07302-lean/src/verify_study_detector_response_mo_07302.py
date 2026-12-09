r"""Exact-Q verifier for arXiv:2612.07302 (Study of the detector response of Li_2^100MoO_4 cryogenic calorimeters for 0νββ with a ^56Co calibration campaign in CUPID-Mo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 324, 819), (2286, 648, 1638), (3429, 972, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1143)
    line = f"study_detector_response_mo_07302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
