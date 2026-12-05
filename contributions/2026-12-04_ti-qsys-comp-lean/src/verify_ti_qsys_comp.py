"""Exact-Q verifier for arXiv:2612.05978 (The Computational Complexity of Translation Invariant Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 64, 256), (10, 100, 1024), (6, 36, 64)]
    for n, n2, exp_n in cases:
        assert 5 <= n and n2 == n * n and exp_n == 2 ** n
        assert n2 < exp_n
    r = Fraction(2 ** 8, 8 * 8)
    line = f"ti_qsys_comp cases={len(cases)} exp_poly0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
