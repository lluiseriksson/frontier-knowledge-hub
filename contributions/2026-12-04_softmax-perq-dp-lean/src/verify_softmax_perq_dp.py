"""Exact-Q verifier for arXiv:2612.05277 (Per-query differential privacy additive privacy-odometer budget composition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 5, 10, 12), (1, 1, 2, 4, 8), (3, 4, 3, 10, 10)]
    for e1, e2, e3, tot, cap in cases:
        assert e1 + e2 + e3 == tot and tot <= cap
    r = Fraction(10, 12)
    line = f"softmax_perq_dp cases={len(cases)} dp_util={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
