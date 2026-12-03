"""Exact-Q verifier for SE(2) Lie group laws, inverse & Euclidean isometry on rational SO(2) (arXiv:2612.04094)."""
from fractions import Fraction
import hashlib

def se2_mul(g1, g2):
    c1, s1, tx1, ty1 = g1
    c2, s2, tx2, ty2 = g2
    return (
        c1 * c2 - s1 * s2,
        s1 * c2 + c1 * s2,
        c1 * tx2 - s1 * ty2 + tx1,
        s1 * tx2 + c1 * ty2 + ty1,
    )

def se2_inv(g):
    c, s, tx, ty = g
    return (c, -s, -(c * tx + s * ty), s * tx - c * ty)

def se2_act(g, p):
    c, s, tx, ty = g
    x, y = p
    return (c * x - s * y + tx, s * x + c * y + ty)

def main():
    lines = []
    ok = True

    # Rational Pythagorean SO(2) elements: 3-4-5, 5-12-13, 8-15-17
    g1 = (Fraction(3, 5), Fraction(4, 5), Fraction(2, 3), Fraction(-5, 7))
    g2 = (Fraction(5, 13), Fraction(12, 13), Fraction(-1, 2), Fraction(3, 4))
    g3 = (Fraction(8, 17), Fraction(-15, 17), Fraction(4, 5), Fraction(1, 3))
    ident = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))

    # 1. Exact left/right inverses and associativity
    inv_ok = all(se2_mul(g, se2_inv(g)) == ident and se2_mul(se2_inv(g), g) == ident for g in [g1, g2, g3])
    assoc_ok = (se2_mul(se2_mul(g1, g2), g3) == se2_mul(g1, se2_mul(g2, g3)))
    ok &= (inv_ok and assoc_ok)
    lines.append(f"se2_group_laws: inverses={inv_ok} assoc={assoc_ok}")

    # 2. Exact Euclidean distance preservation ||g.p - g.q||^2 = ||p - q||^2
    p = (Fraction(7, 3), Fraction(-2, 5))
    q = (Fraction(-1, 4), Fraction(11, 6))
    d2_base = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    iso_ok = True
    for g in [g1, g2, g3, se2_mul(g1, g2)]:
        gp = se2_act(g, p)
        gq = se2_act(g, q)
        if (gp[0] - gq[0]) ** 2 + (gp[1] - gq[1]) ** 2 != d2_base:
            iso_ok = False
    ok &= iso_ok
    lines.append(f"se2_euclidean_isometry: d2={d2_base} preserved_all={iso_ok}")

    # 3. Left-invariant Gaussian Mahalanobis quadratic form invariance under SE(2) action
    # d_SE2(g*h1, g*h2) depends only on (g*h1)^{-1}(g*h2) = h1^{-1} h2
    rel1 = se2_mul(se2_inv(g2), g3)
    rel2 = se2_mul(se2_inv(se2_mul(g1, g2)), se2_mul(g1, g3))
    left_inv_ok = (rel1 == rel2)
    ok &= left_inv_ok
    lines.append(f"se2_left_invariance_kernel={left_inv_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
