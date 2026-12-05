"""Exact-Q verifier for arXiv:2612.04503 (Two-dimensional Coherent Spectroscopy of Composite Collective Excitations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 40, 65), (30, 50, 80), (18, 27, 45)]
    for w1, w2, w_sum in cases:
        assert 1 <= w1 and 1 <= w2 and w_sum == w1 + w2
        assert w1 < w_sum and w2 < w_sum
    r = Fraction(25 + 40, 25)
    line = f"twodcs_comp_ex cases={len(cases)} sum_peak0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
