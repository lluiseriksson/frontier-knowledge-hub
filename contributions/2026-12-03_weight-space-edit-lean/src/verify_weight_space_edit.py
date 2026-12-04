"""Exact-Q verifier for arXiv:2612.02470 (Weight-space programming sparse edit bound)."""
import hashlib
from fractions import Fraction

def main():
    deltas = [Fraction(1, 20), Fraction(-3, 100), Fraction(2, 50)]
    xs = [Fraction(4, 5), Fraction(-1, 1), Fraction(3, 4)]
    eps = max(abs(d) for d in deltas)
    m = max(abs(x) for x in xs)
    shift = sum(d * x for d, x in zip(deltas, xs))
    bound = len(deltas) * eps * m
    assert abs(shift) <= bound
    line = f"shift={shift} abs_shift={abs(shift)} bound={bound}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
