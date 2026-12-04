"""Exact-Q verifier for arXiv:2612.00966 (Binary cellular automata to synchronous Ising spin bijection s = 2b - 1)."""
import hashlib

def main():
    spins = [2 * b - 1 for b in (0, 1)]
    assert spins == [-1, 1] and all(s * s == 1 for s in spins)
    line = f"b0_spin={spins[0]} b1_spin={spins[1]} unit_norm_sq=1"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
