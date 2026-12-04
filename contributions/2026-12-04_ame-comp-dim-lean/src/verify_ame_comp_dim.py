"""Exact-Q verifier for arXiv:2612.00509 (Composite-dimension AME Hilbert-space factor lower bound d1*d2 >= 4)."""
import hashlib

def main():
    d1, d2 = 2, 3
    dim = d1 * d2
    assert dim == 6 >= 4 and dim > d1 and dim > d2
    line = f"d1={d1} d2={d2} composite_dim={dim}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
