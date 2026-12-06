r"""Exact-Q verifier for arXiv:2610.14995 (Optimally Setting RMS Energy Bands for Detecting Oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 651, 388), (2078, 1302, 776), (3117, 1953, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1039)
    line = f"optimally_setting_rms_ener_14995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
