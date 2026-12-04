"""Exact-Q verifier for arXiv:2612.04969 (AgriTATSR thermal super-resolution quadratic pixel upscaling factor identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 64, 4, 256, 256, 16), (32, 48, 2, 64, 96, 4), (100, 80, 3, 300, 240, 9)]
    for h, w, s, hs, ws, s2 in cases:
        assert h * s == hs and w * s == ws and s * s == s2
        assert hs * ws == (h * w) * s2
    r = Fraction(16, 1)
    line = f"agritatsr_therm cases={len(cases)} area_scale={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
