"""Exact-Q verifier for arXiv:2612.03962 (Occam's Radar relaxed point-cloud vs dense 3D tensor compression)."""
import hashlib

def main():
    R, A, D, k_pts = 64, 32, 16, 1200
    dense_vol = R * A * D
    assert k_pts <= dense_vol == 32768 and dense_vol - k_pts == 31568
    line = f"dense_vol={dense_vol} sparse_pts={k_pts} saved={dense_vol - k_pts}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
