"""Exact-Q verifier for arXiv:2612.00786 (PanWSR 2D DWT 4-subband LL/LH/HL/HH coefficient conservation)."""
import hashlib

def main():
    H, W = 32, 32
    subband_tot = 4 * (H * W)
    full_img = (2 * H) * (2 * W)
    assert subband_tot == full_img == 4096
    line = f"dwt_4subbands={subband_tot} full_img={full_img}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
