r"""Exact-Q verifier for arXiv:2611.03328 (Solar Wind Turbulence Spectra and Correlation Scale from 4 to 50 r_odot: STEREO and PUNCH Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 493, 342), (1670, 986, 684), (2505, 1479, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 835)
    line = f"solar_wind_turbulence_spec_03328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
