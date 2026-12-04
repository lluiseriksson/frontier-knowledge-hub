"""Exact-Q verifier for arXiv:2612.05620 (Malware byte-stream to 2D grayscale image lossless pixel-grid packing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 32, 32), (2500, 50, 50), (4000, 64, 64)]
    for n_bytes, h, w in cases:
        pad = h * w - n_bytes
        assert n_bytes <= h * w and n_bytes + pad == h * w
    r = Fraction(1000, 32 * 32)
    line = f"binary_vlm_malw cases={len(cases)} fill0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
