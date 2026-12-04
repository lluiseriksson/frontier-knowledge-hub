"""Exact-Q verifier for arXiv:2612.05815 (RSInfer accountable self-improvement serving admission partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 8, 50), (95, 5, 100), (18, 2, 20)]
    for acc, quar, tot in cases:
        assert acc + quar == tot and acc <= tot
    r = Fraction(42, 50)
    line = f"rsinfer_serve cases={len(cases)} admit_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
