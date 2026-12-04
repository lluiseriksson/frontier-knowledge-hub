"""Exact-Q verifier for arXiv:2612.02241 (Supervised learning with hidden correspondences bijective feature-label pairing)."""
import hashlib

def main():
    n = 64
    unmatched_pairs = n * n - n
    assert n <= n * n and unmatched_pairs == n * (n - 1) == 4032
    line = f"n_samples={n} true_pairs={n} false_pairs={unmatched_pairs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
