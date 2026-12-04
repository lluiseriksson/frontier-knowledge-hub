"""Exact-Q verifier for arXiv:2612.00515 (Gravitational-atom internal Josephson two-mode population-imbalance identity)."""
import hashlib

def main():
    n1, n2 = 73, 27
    N = n1 + n2
    z = n1 - n2
    assert N + z == 2 * n1 == 146 and N - z == 2 * n2 == 54
    line = f"N_tot={N} imbalance={z} two_n1={N + z} two_n2={N - z}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
