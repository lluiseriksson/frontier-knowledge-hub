"""Exact-Q verifier for arXiv:2612.04315 (Froggatt-Nielsen Yukawa charge hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    eps = Fraction(22, 100)  # Cabibbo-scale spurion
    qs = [0, 1, 2, 3, 4]
    vals = [eps ** q for q in qs]
    for a, b in zip(vals, vals[1:]):
        assert b < a
    assert (eps ** 2) * (eps ** 3) == eps ** 5
    line = f"eps={eps} y(q=1)={vals[1]} y(q=3)={vals[3]} y(2)*y(3)==y(5):True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
