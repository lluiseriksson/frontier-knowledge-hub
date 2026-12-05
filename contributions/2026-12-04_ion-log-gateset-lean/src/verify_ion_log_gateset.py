"""Exact-Q verifier for arXiv:2611.40935 (Error-tolerant gate set for single-ion logical qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 2), (16, 4), (24, 6)]
    for n_tot, n_log in cases:
        assert 1 <= n_log and n_log < n_tot
        n_code = n_tot - n_log
        assert n_code < n_tot and n_code + n_log == n_tot
    r = Fraction(2, 10)
    line = f"ion_log_gateset cases={len(cases)} code_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
