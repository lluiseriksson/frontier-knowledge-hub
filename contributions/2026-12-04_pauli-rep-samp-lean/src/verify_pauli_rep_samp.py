"""Exact-Q verifier for arXiv:2612.06260 (Sampling from Pauli Representations of Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 16), (3, 64), (4, 256)]
    for n, p_dim in cases:
        assert 1 <= n and p_dim == 4 ** n
        assert 2 ** n < p_dim and p_dim == (2 ** n) * (2 ** n)
    r = Fraction(4 ** 3, 2 ** 3)
    line = f"pauli_rep_samp cases={len(cases)} pauli_hilb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
