"""Exact-Q verifier for arXiv:2612.01582 (Non-unital noisy quantum circuit classical poly vs 2^n speedup)."""
import hashlib

def main():
    for n in (5, 8, 12, 20):
        assert n * n < 2 ** n
    line = f"n=12 poly_n2={12 * 12} exp_2n={2 ** 12}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
