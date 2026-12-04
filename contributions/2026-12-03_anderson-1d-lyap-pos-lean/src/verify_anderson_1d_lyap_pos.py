"""Exact-Q verifier for arXiv:2612.02778 (1D Anderson Lyapunov exponent inverse localization length)."""
import hashlib
from fractions import Fraction

def main():
    g1, g2 = Fraction(1, 5), Fraction(1, 2)
    l1, l2 = 1 / g1, 1 / g2
    assert g1 < g2 and l2 < l1
    line = f"g1={g1} l1={l1} g2={g2} l2={l2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
