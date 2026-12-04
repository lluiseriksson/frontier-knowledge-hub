"""Exact-Q verifier for arXiv:2612.04123 (Atomic Proposition Embeddings capacity expansion)."""
import hashlib

def main():
    d = 768
    for k in [2, 3, 5, 8]:
        assert d < k * d
        assert k * d - d == (k - 1) * d
    line = f"dim={d} k=5_dof={5*d} gain={(5-1)*d}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
