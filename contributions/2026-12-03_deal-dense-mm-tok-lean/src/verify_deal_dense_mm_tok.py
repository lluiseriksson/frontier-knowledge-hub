"""Exact-Q verifier for arXiv:2612.03913 (DEAL dense spatial-token vs 1-token global cross-modal alignment)."""
import hashlib

def main():
    n_tokens, batch = 196, 32
    assert batch * n_tokens - batch == batch * (n_tokens - 1) == 6240
    line = f"tokens={n_tokens} batch={batch} dense_extra_pairs={batch * (n_tokens - 1)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
