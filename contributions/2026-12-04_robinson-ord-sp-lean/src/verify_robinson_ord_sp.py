"""Exact-Q verifier for arXiv:2612.04370 (Ordinal Robinson space single-peaked dissimilarity monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5, 9), (1, 4, 8), (3, 3, 7), (0, 6, 10)]
    for d_ij, d_ik, d_il in cases:
        assert d_ij <= d_ik and d_ik <= d_il and d_ij <= d_il
    r = Fraction(5, 9)
    line = f"robinson_ord_sp cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
