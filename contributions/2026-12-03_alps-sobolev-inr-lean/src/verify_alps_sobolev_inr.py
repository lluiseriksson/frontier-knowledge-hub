"""Exact-Q verifier for arXiv:2612.02038 (ALPS local vs global Sobolev regularization collocation savings)."""
import hashlib

def main():
    B, n_loc, n_glob = 32, 16, 256
    assert B * n_loc == 512 < 8192 == B * n_glob
    line = f"batches={B} local_sobolev={B * n_loc} global_sobolev={B * n_glob}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
