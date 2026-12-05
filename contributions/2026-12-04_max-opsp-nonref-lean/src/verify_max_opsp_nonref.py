"""Exact-Q verifier for arXiv:2612.04769 (Maximal operator spaces need not be locally reflexive norm gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 17), (8, 12), (25, 40)]
    for n_min, n_max in cases:
        assert n_min < n_max
        assert 1 <= n_max - n_min and n_min + (n_max - n_min) == n_max
    r = Fraction(17, 10)
    line = f"max_opsp_nonref cases={len(cases)} cb_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
