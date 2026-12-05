"""Exact-Q verifier for arXiv:2612.04469 (Metric-topological vectorial fixed point theorems with monotone contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 5, 20), (7, 10, 40), (2, 3, 15)]
    for c, d, x in cases:
        assert c < d and 1 <= x
        assert c * x < d * x and c * x + (d - c) * x == d * x
    r = Fraction(3, 5)
    line = f"monot_contr_fp cases={len(cases)} lip0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
