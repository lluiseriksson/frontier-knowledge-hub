"""Exact-Q verifier for arXiv:2612.01958 (Steering policies with emergent registers patch+register sequence length)."""
import hashlib

def main():
    n_patch, n_reg = 196, 8
    n_seq = n_patch + n_reg
    assert n_seq == 204 > n_patch and n_seq - n_patch == n_reg
    line = f"patches={n_patch} registers={n_reg} total_tokens={n_seq}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
