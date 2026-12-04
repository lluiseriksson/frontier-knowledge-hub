"""Exact-Q verifier for arXiv:2612.02256 (Wide-field millimeter survey thermal noise scaling)."""
import hashlib
from fractions import Fraction

def main():
    omega, t_obs = Fraction(2000, 1), Fraction(1000, 1)
    n1, n2 = 10000, 50000
    var1 = omega / (n1 * t_obs)
    var2 = omega / (n2 * t_obs)
    assert var2 < var1 and var1 / var2 == Fraction(5, 1)
    line = f"var1={var1} var2={var2} gain={var1 / var2}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
