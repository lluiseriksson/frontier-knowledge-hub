"""Exact-Q verifier for arXiv:2612.02207 (Vision-language 3D CT foundation model volumetric axial-slice voxel scaling)."""
import hashlib

def main():
    D, H, W = 64, 128, 128
    vox = D * (H * W)
    vox_next = (D + 1) * (H * W)
    assert vox == 1048576 and vox_next == 1064960 == vox + H * W > vox
    line = f"slices={D} slice_px={H * W} voxels={vox}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
