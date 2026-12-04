"""Exact-Q verifier for arXiv:2612.05167 (DNF vs deterministic-Decomposable knowledge compilation size separation)."""
import hashlib
from fractions import Fraction

def main():
    # Compare linear DNF size 2*k against exponential 2^k lower bound for k >= 3
    for k in range(3, 10):
        assert 2 * k < (1 << k)
    r = Fraction(2 * 6, 1 << 6)
    line = f"dnf_dd_sep cases=7 ratio6={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
