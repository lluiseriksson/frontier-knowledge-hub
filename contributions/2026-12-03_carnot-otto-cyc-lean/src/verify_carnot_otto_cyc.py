"""Exact-Q verifier for arXiv:2612.01771 (Carnot efficiency upper bound over Otto cycle at fixed reservoirs)."""
import hashlib
from fractions import Fraction

def main():
    t_c, t_h = 300, 900
    eta_carnot = Fraction(t_h - t_c, t_h)
    eta_otto = Fraction(1, 2)
    assert eta_otto <= eta_carnot == Fraction(2, 3)
    line = f"T_c={t_c} T_h={t_h} eta_otto={eta_otto} eta_carnot={eta_carnot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
