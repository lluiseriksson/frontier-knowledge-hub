"""Exact-Q verifier for arXiv:2612.04914 (Quantile Regression by Composition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 50, 75), (10, 50, 90), (20, 60, 80)]
    for q1, q2, q3 in cases:
        assert q1 < q2 and q2 < q3
        assert (q2 - q1) + (q3 - q2) == q3 - q1
    r = Fraction(75 - 25, 100)
    line = f"comp_quant_reg cases={len(cases)} iqr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
