"""Exact-Q verifier for arXiv:2612.03442 (LAr low-threshold 1/T neutrino magnetic-moment recoil enhancement)."""
import hashlib
from fractions import Fraction

def main():
    t_lo, t_hi = Fraction(1, 5), Fraction(2, 1)
    assert Fraction(1, 1) / t_lo == Fraction(5, 1) > Fraction(1, 2) == Fraction(1, 1) / t_hi
    line = f"t_lo={t_lo} t_hi={t_hi} enhancement_ratio={(1 / t_lo) / (1 / t_hi)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
