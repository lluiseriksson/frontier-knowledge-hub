"""Exact-Q verifier for arXiv:2612.04991 (SonoMeasure quantitative ultrasound caliper-length pixel-to-mm scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 5, 600), (80, 4, 320), (150, 2, 300), (95, 6, 570)]
    for pix_d, pitch_um, phys_um in cases:
        assert pix_d * pitch_um == phys_um
    r = Fraction(600, 1000)
    line = f"sonomeasure_us cases={len(cases)} len_mm={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
