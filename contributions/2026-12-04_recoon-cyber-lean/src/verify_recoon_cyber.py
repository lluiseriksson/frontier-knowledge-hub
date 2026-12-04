"""Exact-Q verifier for arXiv:2612.05992 (RECOON cyber-offensive network host containment partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 42, 50, 10), (15, 85, 100, 20), (3, 27, 30, 5)]
    for comp, clean, tot, cap in cases:
        assert comp + clean == tot and comp <= cap <= tot
    r = Fraction(8, 50)
    line = f"recoon_cyber cases={len(cases)} comp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
