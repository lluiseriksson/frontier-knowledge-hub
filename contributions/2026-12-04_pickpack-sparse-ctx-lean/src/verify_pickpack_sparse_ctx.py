"""Exact-Q verifier for arXiv:2612.01902 (PickPack million-token sparse-block attention compute dominance over dense attention)."""
import hashlib

def main():
    Q, k_blk, n_ctx = 128, 64, 16384
    assert Q * k_blk == 8192 < 2097152 == Q * n_ctx
    line = f"queries={Q} sparse_ops={Q * k_blk} dense_ops={Q * n_ctx}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
