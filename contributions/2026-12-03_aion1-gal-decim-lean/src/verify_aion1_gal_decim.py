"""Exact-Q verifier for arXiv:2612.02518 (AION-1 2D two-fold spatial decimation 4x pixel reduction)."""
import hashlib

def main():
    h, w = 64, 64
    full_px = (2 * h) * (2 * w)
    decim_px = h * w
    assert full_px == 4 * decim_px == 16384
    line = f"full_px={full_px} decim_px={decim_px}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
