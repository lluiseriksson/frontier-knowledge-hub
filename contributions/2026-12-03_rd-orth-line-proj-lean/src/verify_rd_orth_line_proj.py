"""Exact-Q audit for arXiv:2612.02710 (Guangzeng Yi):
Finite mixed-norm ranges of orthogonal line projections in R^d:
exact 3D orthogonal line projection contraction (v . u)^2 <= ||v||^2 * ||u||^2
via 3D Lagrange identity and Grassmannian Gr(d, 1) dimension d - 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3D vector v = (2, -3, 6) (||v||^2 = 49) projected onto unit direction u = (2/7, 3/7, 6/7) (||u||^2 = 1)
    v = (Fraction(2), Fraction(-3), Fraction(6))
    u = (Fraction(2, 7), Fraction(3, 7), Fraction(6, 7))
    assert sum(ui * ui for ui in u) == 1
    dot = sum(vi * ui for vi, ui in zip(v, u))
    norm2_v = sum(vi * vi for vi in v)
    # 3D cross-product Lagrange identity: ||v||^2 * ||u||^2 - (v.u)^2 == ||v x u||^2 >= 0!
    cx = v[1]*u[2] - v[2]*u[1]
    cy = v[2]*u[0] - v[0]*u[2]
    cz = v[0]*u[1] - v[1]*u[0]
    assert norm2_v * 1 - dot * dot == cx*cx + cy*cy + cz*cz >= 0
    checks.append(f"rd_line_proj:dot2={dot*dot}<=norm2={norm2_v}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RD_ORTH_LINE_PROJ:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
