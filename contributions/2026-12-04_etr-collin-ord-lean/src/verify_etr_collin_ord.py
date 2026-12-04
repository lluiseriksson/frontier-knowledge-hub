"""Exact-Q verifier for arXiv:2612.05853 (ETR collinearity & order-type orientation determinant translation invariance)."""
import hashlib
from fractions import Fraction

def orient2d(x1, y1, x2, y2, x3, y3):
    return (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)

def main():
    triples = [((1, 2), (4, 5), (7, 8)), ((0, 0), (3, 1), (1, 4)), ((-2, 3), (2, -1), (5, 6))]
    shifts = [(10, -7), (-3, 12), (4, 4)]
    for ((x1, y1), (x2, y2), (x3, y3)), (dx, dy) in zip(triples, shifts):
        o0 = orient2d(x1, y1, x2, y2, x3, y3)
        o1 = orient2d(x1 + dx, y1 + dy, x2 + dx, y2 + dy, x3 + dx, y3 + dy)
        assert o0 == o1
    assert orient2d(1, 2, 4, 5, 7, 8) == 0
    r = Fraction(orient2d(0, 0, 3, 1, 1, 4), 1)
    line = f"etr_collin_ord triples={len(triples)} orient1={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
