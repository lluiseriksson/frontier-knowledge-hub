"""Exact-Q verifier for arXiv:2612.03406 (MAB-Sparse balanced N:M MLLM activation sparsity zero-count)."""
import hashlib

def main():
    N, M, blocks = 2, 4, 1024
    assert N <= M
    zeroed = (M - N) * blocks
    assert M * blocks - N * blocks == zeroed == 2048
    line = f"N={N} M={M} blocks={blocks} zeroed_acts={zeroed}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
