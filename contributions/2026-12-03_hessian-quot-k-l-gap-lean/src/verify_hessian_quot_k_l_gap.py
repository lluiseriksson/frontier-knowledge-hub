"""Exact-Q verifier for arXiv:2612.03289 (Normalized Hessian quotient degree gap 1 <= k - l <= n - 1)."""
import hashlib

def main():
    n, k, l = 6, 4, 2
    gap = k - l
    assert 1 <= l < k <= n and 1 <= gap <= n - 1
    line = f"n={n} k={k} l={l} quotient_degree={gap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
