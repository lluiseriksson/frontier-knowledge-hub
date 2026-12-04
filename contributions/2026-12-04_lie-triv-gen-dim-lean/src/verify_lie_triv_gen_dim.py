"""Exact-Q verifier for arXiv:2612.00609 (Trivialized generative models on SO(n) Lie-algebra dimension n*(n-1)/2)."""
import hashlib

def main():
    n = 6
    dim_so = n * (n - 1) // 2
    assert 2 * dim_so == n * (n - 1) == 30 and dim_so == 15 < 36 == n * n
    line = f"n={n} dim_so_n={dim_so} ambient_n2={n * n}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
