#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02602 (ColPiPNN multi-vector Chamfer bounds)."""
import hashlib
from fractions import Fraction

def dot(u, v):
    return sum(a * b for a, b in zip(u, v))

def chamfer(Q, D):
    return sum(max(dot(q, d) for d in D) for q in Q)

def main() -> None:
    Q = [(Fraction(1, 1), Fraction(0, 1)), (Fraction(0, 1), Fraction(1, 1)), (Fraction(1, 2), Fraction(1, 2))]
    D1 = [(Fraction(3, 5), Fraction(4, 5)), (Fraction(4, 5), Fraction(3, 5))]
    D2 = D1 + [(Fraction(9, 10), Fraction(1, 10))]
    c1, c2 = chamfer(Q, D1), chamfer(Q, D2)
    assert c2 >= c1
    # Partition centroid upper bound
    centroid = (Fraction(7, 10), Fraction(7, 10))
    # Max L1 residual per query dot
    r = max(abs(dot(q, d) - dot(q, centroid)) for q in Q for d in D1)
    ub = sum(dot(q, centroid) for q in Q) + len(Q) * r
    assert c1 <= ub
    lines = [f"chamfer_D1={c1} chamfer_D2={c2} centroid_ub={ub} radius={r}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
