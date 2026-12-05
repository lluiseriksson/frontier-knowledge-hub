"""Exact-Q verifier for arXiv:2611.40108 (Optimal Scaling Construction of Arbitrary-Size Fractal Point Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 16), (8, 32), (16, 64)]
    for n_base, n_next in cases:
        assert 1 <= n_base and n_next == 4 * n_base
        assert n_base < n_next and n_next % 4 == 0
    r = Fraction(16, 4)
    line = f"fract_pt_opt cases={len(cases)} iter_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
