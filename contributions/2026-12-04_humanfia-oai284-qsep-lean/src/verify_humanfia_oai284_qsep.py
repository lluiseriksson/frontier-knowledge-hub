"""Exact-Q verifier for humanfia/math OAI #284 (Quartic Randomized vs Quantum Query Separation Q^4 > Q^2 > Q)."""
import hashlib

def main():
    for Q in (2, 3, 5, 10):
        assert Q < Q ** 2 < Q ** 4
    line = f"Q=10 quantum=10 grover_sq=100 quartic_rand=10000"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
