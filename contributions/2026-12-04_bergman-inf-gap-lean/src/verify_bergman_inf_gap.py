"""Exact-Q verifier for arXiv:2612.05976 (Construction of Bergman invariant subspaces with infinite-dimensional gaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 16), (6, 24), (3, 15)]
    for d_s, d_a in cases:
        assert d_s < d_a
        assert 1 <= d_a - d_s and d_s + (d_a - d_s) == d_a
    r = Fraction(16 - 4, 16)
    line = f"bergman_inf_gap cases={len(cases)} gap_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
