"""Exact-Q verifier for sphere-section sagitta geometry & 2D Delaunay in-circle edge-flip predicate (arXiv:2612.03191)."""
from fractions import Fraction
import hashlib

def incircle_det(a, b, c, p):
    # Standard 2D CCW triangle (a,b,c) in-circle determinant: >0 strictly inside, =0 cocircular, <0 outside
    ax, ay = a[0] - p[0], a[1] - p[1]
    bx, by = b[0] - p[0], b[1] - p[1]
    cx, cy = c[0] - p[0], c[1] - p[1]
    al = ax * ax + ay * ay
    bl = bx * bx + by * by
    cl = cx * cx + cy * cy
    return ax * (by * cl - cy * bl) - ay * (bx * cl - cx * bl) + al * (bx * cy - cx * by)

def main():
    lines = []
    ok = True

    # 1. Sphere-section radius^2 = R^2 - h^2 = s*(2R - s) where sagitta s = R - h
    sag_ok = True
    for R, h in [(Fraction(5), Fraction(3)), (Fraction(13), Fraction(5)), (Fraction(1), Fraction(4, 5))]:
        s = R - h
        r2 = R * R - h * h
        if not (r2 == s * (2 * R - s) and r2 > 0 and r2 <= R * R):
            sag_ok = False
    ok &= sag_ok
    lines.append(f"sphere_section_sagitta_identity={sag_ok}")

    # 2. Cocircular unit square: (0,0), (1,0), (1,1), (0,1) have incircle_det == 0
    sq_det = incircle_det((Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(1), Fraction(1)), (Fraction(0), Fraction(1)))
    # Interior point (1/2, 1/2) -> strictly positive; exterior point (2, 2) -> strictly negative
    in_det = incircle_det((Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(1), Fraction(1)), (Fraction(1, 2), Fraction(1, 2)))
    out_det = incircle_det((Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(1), Fraction(1)), (Fraction(2), Fraction(2)))
    circ_ok = (sq_det == 0 and in_det == Fraction(1, 2) > 0 and out_det == Fraction(-4) < 0)
    ok &= circ_ok
    lines.append(f"unit_square_incircle: cocirc={sq_det} inside={in_det} outside={out_det} ok={circ_ok}")

    # 3. Delaunay edge flip on elongated diamond A=(0,0), B=(2,-1), C=(4,0), D=(2,1):
    # Diagonal AC violates Delaunay (D is inside circumcircle of ABC); flipping to BD restores empty-circle (<0)!
    A, B, C, D = (Fraction(0), Fraction(0)), (Fraction(2), Fraction(-1)), (Fraction(4), Fraction(0)), (Fraction(2), Fraction(1))
    bad_diag = incircle_det(A, B, C, D)   # > 0 => non-Delaunay!
    good_diag = incircle_det(A, B, D, C)  # < 0 => Delaunay!
    flip_ok = (bad_diag > 0 and good_diag < 0 and bad_diag == -good_diag)
    ok &= flip_ok
    lines.append(f"delaunay_diamond_flip: bad_AC={bad_diag} good_BD={good_diag} exact_sign_flip={flip_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
