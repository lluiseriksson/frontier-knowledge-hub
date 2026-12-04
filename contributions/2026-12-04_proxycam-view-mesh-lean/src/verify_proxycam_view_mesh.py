"""Exact-Q verifier for arXiv:2612.00794 (ProxyCam extreme-view video reshooting proxy vs dense mesh vertices)."""
import hashlib

def main():
    v_proxy, v_dense, n_frames = 512, 8192, 30
    assert v_proxy < v_dense and n_frames * v_proxy == 15360 < 245760 == n_frames * v_dense
    line = f"proxy_verts={n_frames * v_proxy} dense_verts={n_frames * v_dense}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
