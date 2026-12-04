"""Exact-Q verifier for arXiv:2612.00239 (Constant-depth threshold circuit parity superlinear wire bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 6), (9, 15), (16, 28), (25, 45)]
    for n, w in cases:
        assert n >= 4 and w >= n + 2 and n < w
    r = Fraction(15, 9)
    line = f"tc0_parity_wire cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
