"""Exact-Q verifier for arXiv:2612.04993 (Homographic planar capture navigation 2x2 invertible determinant multiplicativity)."""
import hashlib
from fractions import Fraction

def det2(m):
    return m[0]*m[3] - m[1]*m[2]

def mul2(a, b):
    return (
        a[0]*b[0] + a[1]*b[2], a[0]*b[1] + a[1]*b[3],
        a[2]*b[0] + a[3]*b[2], a[2]*b[1] + a[3]*b[3],
    )

def main():
    pairs = [((2, 1, 1, 3), (4, 1, 2, 2)), ((3, -1, 2, 5), (1, 2, -1, 4))]
    for a, b in pairs:
        assert det2(mul2(a, b)) == det2(a) * det2(b)
    r = Fraction(det2(mul2(pairs[0][0], pairs[0][1])), 1)
    line = f"homog_nav_plan cases={len(pairs)} det_prod={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
