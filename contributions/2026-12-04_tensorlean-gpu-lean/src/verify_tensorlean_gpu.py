"""Exact-Q verifier for arXiv:2612.05654 (TensorLean GPU kernel 1D tiled thread-index in-bounds & injectivity)."""
import hashlib
from fractions import Fraction

def main():
    # For gridDim blocks of blockDim threads, gid = b * blockDim + t is strictly in [0, gridDim * blockDim)
    cases = [(8, 32), (16, 64), (4, 128)]
    for grid_dim, block_dim in cases:
        seen = set()
        for b in range(grid_dim):
            for t in range(block_dim):
                gid = b * block_dim + t
                assert 0 <= gid < grid_dim * block_dim
                seen.add(gid)
        assert len(seen) == grid_dim * block_dim
    r = Fraction(8 * 32, 256)
    line = f"tensorlean_gpu cases={len(cases)} cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
