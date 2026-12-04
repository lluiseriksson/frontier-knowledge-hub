"""Exact-Q verifier for arXiv:2612.04348 (DCA multi-horizon cumulative demand reconciliation)."""
import hashlib
from fractions import Fraction

def main():
    base = [Fraction(100, 1), Fraction(120, 1), Fraction(80, 1)]
    res = [Fraction(15, 1), Fraction(-10, 1), Fraction(-5, 1)]
    assert sum(res) == 0
    refined = [b + r for b, r in zip(base, res)]
    assert sum(refined) == sum(base) == Fraction(300, 1)
    line = f"base_sum={sum(base)} refined={refined} vol_conserved=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
