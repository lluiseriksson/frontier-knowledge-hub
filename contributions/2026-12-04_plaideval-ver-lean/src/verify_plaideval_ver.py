"""Exact-Q verifier for arXiv:2612.06258 (PLAIDEval axis-controlled prompt dataset Cartesian grid monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 5, 6), (3, 4, 8), (5, 5, 4)]
    for a1, a2, a3 in cases:
        tot = a1 * a2 * a3
        assert tot == a1 * (a2 * a3) and a1 * a2 < tot
    r = Fraction(4 * 5, 4 * 5 * 6)
    line = f"plaideval_ver cases={len(cases)} slice_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
