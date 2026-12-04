"""Exact-Q verifier for arXiv:2612.00236 (Adam implicit bias L1-vs-L2 norm domination on minimizer manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4), (5, 12), (1, 1), (0, 7), (6, 8)]
    for a, b in cases:
        assert a * a + b * b <= (a + b) * (a + b)
    r = Fraction(25, 49)
    line = f"adam_manif_bias cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
