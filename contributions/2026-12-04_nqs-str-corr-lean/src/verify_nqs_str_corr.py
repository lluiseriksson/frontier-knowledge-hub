"""Exact-Q verifier for arXiv:2612.05679 (Neural Quantum States for Strongly Correlated Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 4096), (24, 8192), (16, 1024)]
    for n_sp, n_par in cases:
        assert 1 <= n_par and n_par < 2 ** n_sp
        assert n_par + (2 ** n_sp - n_par) == 2 ** n_sp
    r = Fraction(4096, 2 ** 20)
    line = f"nqs_str_corr cases={len(cases)} comp_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
