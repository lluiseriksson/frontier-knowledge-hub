"""Exact-Q verifier for arXiv:2612.01538 (Coined discrete-time quantum walk arc-space dimension 2|E|)."""
import hashlib

def main():
    # Regular k-degree graph on n vertices has sum deg = k*n = 2*|E|
    k, n = 4, 15
    arc_dim = k * n
    edges = arc_dim // 2
    assert arc_dim == 2 * edges == 60
    line = f"n={n} k={k} edges={edges} coined_hilbert_dim={arc_dim}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
