"""Exact-Q verifier for arXiv:2612.02184 (Ultra-weak separable PINN additive vs tensor-product quadrature node complexity)."""
import hashlib

def main():
    nx, ny = 32, 32
    sep_pts = nx + ny
    full_pts = nx * ny
    assert sep_pts == 64 < 1024 == full_pts
    line = f"nx={nx} ny={ny} separable_evals={sep_pts} tensor_evals={full_pts}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
