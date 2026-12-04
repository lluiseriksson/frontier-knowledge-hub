"""Exact-Q verifier for arXiv:2612.05764 (Separable structure crossing bound m + n < m * n for m >= 2, n >= 3)."""
import hashlib
from fractions import Fraction

def main():
    # Rank-1 separable representation uses m + n parameters vs full m * n matrix; pays off strictly for m >= 2, n >= 3!
    cases = [(2, 3), (4, 5), (16, 16), (32, 64)]
    for m, n in cases:
        assert m + n < m * n
    r = Fraction(16 + 16, 16 * 16)
    line = f"sep_struct_pay cases={len(cases)} ratio16={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
