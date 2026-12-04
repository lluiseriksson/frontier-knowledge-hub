"""Exact-Q verifier for arXiv:2612.04942 (BCO orthogonal-basis 2D integer rotation squared-norm invariance)."""
import hashlib
from fractions import Fraction

def main():
    # Exact Pythagorean orthogonal basis scaling by 5: [[3, -4], [4, 3]]
    vecs = [(2, 1), (-3, 5), (4, -2), (7, 0)]
    for x, y in vecs:
        u = 3*x - 4*y
        v = 4*x + 3*y
        assert u*u + v*v == 25 * (x*x + y*y)
    r = Fraction(25, 1)
    line = f"bco_orth_basis cases={len(vecs)} norm_scale={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
