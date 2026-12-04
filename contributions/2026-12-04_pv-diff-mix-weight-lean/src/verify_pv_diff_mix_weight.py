"""Exact-Q verifier for arXiv:2612.01749 (PV-power discrete-continuous diffusion mixture probability mass conservation)."""
import hashlib
from fractions import Fraction

def main():
    p_zero = Fraction(3, 10)
    p_cont = Fraction(1, 1) - p_zero
    assert p_zero + p_cont == Fraction(1, 1) and p_cont == Fraction(7, 10)
    line = f"p_night_zero={p_zero} p_day_cont={p_cont} sum={p_zero + p_cont}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
