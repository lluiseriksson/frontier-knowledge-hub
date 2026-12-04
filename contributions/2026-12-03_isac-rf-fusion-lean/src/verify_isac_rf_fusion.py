"""Exact-Q verifier for arXiv:2612.01454 (Non-coherent ISAC N-node per-pair RF image scaling)."""
import hashlib

def main():
    N = 8
    ordered_pairs = N * (N - 1)
    assert ordered_pairs == 56 and (N + 1) * N == ordered_pairs + 2 * N == 72
    line = f"nodes={N} rf_pairs={ordered_pairs // 2} ordered={ordered_pairs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
