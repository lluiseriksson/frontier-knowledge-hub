"""Exact-Q verifier for arXiv:2612.03910 (MicroGlue two-tile materials micrograph stitching FOV expansion)."""
import hashlib

def main():
    w1, w2, overlap = 1024, 1024, 128
    w_stitch = w1 + w2 - overlap
    assert overlap < w2 and w_stitch == 1920 > w1
    line = f"w1={w1} w2={w2} overlap={overlap} stitched_fov={w_stitch}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
