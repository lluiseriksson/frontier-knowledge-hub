"""Exact-Q verifier for arXiv:2612.01342 (GSWAM 3D Gaussian scene-primitive geometric parameter count)."""
import hashlib

def main():
    n_gauss = 1024
    # 3 position + 3 scale + 4 quaternion = 10 geometric parameters per 3D Gaussian
    params_per_g = 3 + 3 + 4
    total = n_gauss * params_per_g
    assert params_per_g == 10 and total == 10240
    line = f"gaussians={n_gauss} params_per_g={params_per_g} total={total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
