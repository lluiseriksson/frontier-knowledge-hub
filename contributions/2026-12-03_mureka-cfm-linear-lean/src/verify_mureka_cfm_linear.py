"""Exact-Q verifier for arXiv:2612.01613 (Mureka-Synth conditional flow matching linear path)."""
import hashlib
from fractions import Fraction

def main():
    x0, x1 = Fraction(-3, 2), Fraction(5, 2)
    path = lambda t: (1 - t) * x0 + t * x1
    assert path(Fraction(0, 1)) == x0 and path(Fraction(1, 1)) == x1
    t1, t2 = Fraction(1, 5), Fraction(4, 5)
    vel = (path(t2) - path(t1)) / (t2 - t1)
    assert vel == x1 - x0 == Fraction(4, 1)
    line = f"x0={x0} x1={x1} const_vel={vel}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
