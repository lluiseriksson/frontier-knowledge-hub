"""Exact-Q verifier for arXiv:2612.03947 (VolSDEFactor variance positivity under Euler step)."""
import hashlib
from fractions import Fraction

def main():
    v0, kappa, theta, dt = Fraction(4, 100), Fraction(2, 1), Fraction(5, 100), Fraction(1, 252)
    v_next = v0 + kappa * (theta - v0) * dt
    assert v_next > 0 and v0 <= v_next <= theta
    line = f"v0={v0} v_next={v_next} theta={theta}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
