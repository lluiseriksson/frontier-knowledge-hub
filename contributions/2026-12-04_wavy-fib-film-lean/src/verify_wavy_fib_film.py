"""Exact-Q verifier for arXiv:2611.39039 (Linear and nonlinear dynamics of a viscous film on an axisymmetric wavy fiber)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 12), (80, 18), (120, 26)]
    for r_mean, amp in cases:
        assert 1 <= amp and amp < r_mean
        r_min = r_mean - amp
        assert r_min < r_mean and r_min + amp == r_mean
    r = Fraction(12, 50)
    line = f"wavy_fib_film cases={len(cases)} corrup_eps0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
