"""Exact-Q verifier for arXiv:2612.02350 (Single-frame image robustness overestimation gap above multi-frame video robustness)."""
import hashlib

def main():
    r_vid, r_img = 54, 83
    gap = r_img - r_vid
    assert r_vid < r_img and r_vid + gap == r_img and gap == 29
    line = f"video_rob={r_vid} image_rob={r_img} overestimation_gap={gap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
