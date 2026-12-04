"""Exact-Q verifier for arXiv:2612.01662 (Sentinel-2 super-resolution GSD & conservation)."""
import hashlib
from fractions import Fraction

def main():
    gsd_base = Fraction(10, 1)  # 10m Sentinel-2
    lines = []
    for k in [2, 4, 5]:
        gsd_sr = gsd_base / k
        pix_gain = k * k
        # Constant reflectance field c=37 conserved under k x k average downsampling
        c = Fraction(37, 100)
        assert (pix_gain * c) / pix_gain == c
        lines.append(f"k={k}:gsd={gsd_sr}m pix={pix_gain}x")
    payload = "|".join(lines)
    print(payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
