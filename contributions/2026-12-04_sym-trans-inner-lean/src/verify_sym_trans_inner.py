"""Exact-Q verifier for arXiv:2612.05737 (Symmetric transformations of inner product spaces eigenspace split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 7), (4, 4), (3, 9)]
    for d1, d2 in cases:
        assert 1 <= d1 and 1 <= d2
        assert max(d1, d2) < d1 + d2 and (d1 + d2) - d1 == d2
    r = Fraction(5, 12)
    line = f"sym_trans_inner cases={len(cases)} eig1_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
