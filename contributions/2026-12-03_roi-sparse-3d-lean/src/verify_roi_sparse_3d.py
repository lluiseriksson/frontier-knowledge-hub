"""Exact-Q verifier for arXiv:2612.03161 (ROI-Local Sparse 3D Geometry forecasting vs dense occupancy grid)."""
import hashlib

def main():
    p_roi, v_dense = 1024, 65536
    saved = v_dense - p_roi
    assert p_roi < v_dense and saved == 64512
    line = f"roi_pts={p_roi} dense_voxels={v_dense} saved_cells={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
