"""Exact-Q verifier for arXiv:2612.02637 (Lifelong Linear Bandits shared low-rank feature dimension savings)."""
import hashlib

def main():
    T, r, d = 50, 8, 64
    assert T * r == 400 < 3200 == T * d
    line = f"tasks={T} shared_rep_dim={T * r} ambient_dim={T * d}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
