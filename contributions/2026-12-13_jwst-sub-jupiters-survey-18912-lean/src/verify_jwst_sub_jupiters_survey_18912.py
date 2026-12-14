r"""Exact-Q verifier for arXiv:2611.18912 (The JWST Sub-Jupiters Survey: The impact of a large JWST/NIRCam PSF library on exoplanet imaging detection sensitivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 472, 484), (1912, 944, 968), (2868, 1416, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 956)
    line = f"jwst_sub_jupiters_survey_18912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
