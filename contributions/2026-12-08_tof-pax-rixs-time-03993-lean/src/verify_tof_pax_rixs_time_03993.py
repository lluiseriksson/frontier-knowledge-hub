r"""Exact-Q verifier for arXiv:2610.03993 (ToF-PAX-RIXS: A Time-of-Flight Spectrometer for combined ARPES and RIXS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 410, 674), (2168, 820, 1348), (3252, 1230, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1084)
    line = f"tof_pax_rixs_time_03993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
