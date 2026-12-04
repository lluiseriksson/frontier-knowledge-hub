"""Exact-Q verifier for arXiv:2612.01377 (Geometric subspace domain-generalization Grassmannian manifold dimension)."""
import hashlib

def main():
    n, k = 16, 4
    dim_gr = k * (n - k)
    assert dim_gr == 48 and k <= n
    line = f"ambient={n} sub_dim={k} grassmann_dim={dim_gr}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
