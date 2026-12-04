"""Exact-Q verifier for arXiv:2612.01299 (4K4World 4K vs 1080p feed-forward 3DGS exact 4x pixel ratio)."""
import hashlib

def main():
    w_hd, h_hd = 1920, 1080
    w_4k, h_4k = 2 * w_hd, 2 * h_hd
    assert w_4k * h_4k == 4 * (w_hd * h_hd) == 8294400
    line = f"hd_px={w_hd * h_hd} fourk_px={w_4k * h_4k} exact_ratio=4"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
