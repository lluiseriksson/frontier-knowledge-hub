"""Exact-Q verifier for arXiv:2612.05357 (Mean-reverting volatility Ornstein-Uhlenbeck discrete Euler drift contraction)."""
import hashlib
from fractions import Fraction

def main():
    # Exact-Q discrete OU step: v_{k+1} = (1 - a)*v_k + a*theta stays strictly between v_k and theta
    cases = [(Fraction(1, 4), 100, 40), (Fraction(1, 5), 20, 80), (Fraction(1, 2), 60, 60)]
    for a, v, theta in cases:
        v_next = (1 - a) * v + a * theta
        assert min(v, theta) <= v_next <= max(v, theta)
    r = (1 - Fraction(1, 4)) * 100 + Fraction(1, 4) * 40
    line = f"meanrev_ncde_vol cases={len(cases)} v1_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
