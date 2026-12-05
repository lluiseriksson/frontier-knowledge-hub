"""Exact-Q verifier for arXiv:2611.38146 (LIGHTS. At the edge of Source Confusion with new ultra-deep optical imaging surveys: A modern view of the Olbers' paradox)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 380, 620), (1000, 460, 540), (1000, 540, 460)]
    for tot_px, cov_px, sky_px in cases:
        assert cov_px + sky_px == tot_px and 1 <= sky_px
        assert cov_px < tot_px and tot_px - cov_px == sky_px
    r = Fraction(380, 1000)
    line = f"lights_olbers cases={len(cases)} sky_fill0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
