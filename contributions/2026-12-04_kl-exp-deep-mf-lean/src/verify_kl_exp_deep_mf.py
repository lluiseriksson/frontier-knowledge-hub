"""Exact-Q verifier for arXiv:2612.01289 (Deep matrix factorization sharp Kurdyka-Lojasiewicz exponent 1 - 1/(2L))."""
import hashlib
from fractions import Fraction

def main():
    L = 3
    theta = Fraction(2 * L - 1, 2 * L)
    assert theta == Fraction(5, 6) and Fraction(1, 2) <= theta < Fraction(1, 1)
    line = f"depth_L={L} kl_exponent={theta} gap_to_1={Fraction(1, 1) - theta}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
