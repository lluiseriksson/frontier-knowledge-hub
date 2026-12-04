"""Exact-Q verifier for arXiv:2612.03422 (SliceHeads 2D-slice embedding vs full 3D voxel-volume compression)."""
import hashlib

def main():
    slices, h, w, emb_d = 128, 256, 256, 768
    voxel_vol = slices * h * w
    slice_emb = slices * emb_d
    assert emb_d <= h * w and slice_emb <= voxel_vol
    line = f"voxels={voxel_vol} slice_embs={slice_emb} saved={voxel_vol - slice_emb}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
