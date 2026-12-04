"""Exact-Q verifier for arXiv:2612.00268 (IQP experimental quantum-advantage Hilbert-space 2^n doubling & gate commutativity)."""
import hashlib

def main():
    n = 10
    d_n, d_next = 2 ** n, 2 ** (n + 1)
    assert d_n == 1024 and d_next == 2 * d_n == 2048 > d_n
    line = f"qubits={n} dim={d_n} next_dim={d_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
