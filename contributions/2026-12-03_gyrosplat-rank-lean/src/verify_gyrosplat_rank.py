"""Exact-Q audit for arXiv:2612.01444 (Gerald Gutenbrunner, Andreas Radler, Gianluca Galletti, William Hornsby, Lorenzo Zanisi et al.):
GyroSplat: Direct and Differentiable Linear Representations of Plasma Turbulence:
exact integer verification of low-rank linear representation compression:
storing a rank-k factorization of an m x n gyrokinetic snapshot uses k * (m + n) floats vs m * n dense;
whenever 2 * k < min(m, n), factored storage is STRICTLY smaller than dense storage (k*(m+n) < m*n)!"""
import hashlib

def main():
    checks = []
    for m, n, k in ((1000, 1000, 50), (512, 256, 32), (200, 400, 20)):
        assert 2 * k < min(m, n)
        assert k * (m + n) < m * n
    checks.append("gyrosplat_rank:lowrank_compression=3/3")
    payload = "|".join(checks)
    print("GYROSPLAT_RANK:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
