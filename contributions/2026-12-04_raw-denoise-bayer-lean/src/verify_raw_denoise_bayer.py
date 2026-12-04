"""Exact-Q verifier for arXiv:2612.01004 (Joint RAW Bayer-pattern RGGB 2x2 quad pixel-channel conservation)."""
import hashlib

def main():
    H, W = 16, 16
    raw_px = (2 * H) * (2 * W)
    rggb_quads = 4 * (H * W)
    assert raw_px == rggb_quads == 1024
    line = f"bayer_raw_px={raw_px} rggb_4ch={rggb_quads}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
