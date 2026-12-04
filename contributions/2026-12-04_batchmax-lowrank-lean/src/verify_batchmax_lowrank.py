"""Exact-Q verifier for arXiv:2612.00508 (BatchMax low-rank factorization storage compression r*(m+n) < m*n)."""
import hashlib

def main():
    m, n, r = 64, 64, 8
    lr_params = r * (m + n)
    full_params = m * n
    assert lr_params == 1024 < 4096 == full_params
    line = f"lowrank_params={lr_params} full_params={full_params} saved={full_params - lr_params}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
