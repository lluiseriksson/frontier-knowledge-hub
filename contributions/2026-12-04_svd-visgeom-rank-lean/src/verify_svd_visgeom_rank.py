"""Exact-Q verifier for arXiv:2612.00946 (SVD visual geometry model compression rank-r factorization savings)."""
import hashlib

def main():
    m, n, r = 64, 64, 12
    p_svd = r * (m + n)
    p_dense = m * n
    assert p_svd == 1536 < 4096 == p_dense
    line = f"svd_params={p_svd} dense_params={p_dense}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
