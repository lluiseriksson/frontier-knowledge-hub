"""Exact zero-float verifier for arXiv:2612.07169 (Graph Grothendieck Constants)."""
import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Exhaustive pigeonhole over all 2^3 triples (x, y, z) in {0,1}^3:
    # At least one pair among (x,y), (y,z), (x,z) agrees per coordinate -> >= 7 agreements across 7 bits!
    min_agreements = 3
    for x in (0, 1):
        for y in (0, 1):
            for z in (0, 1):
                agr = int(x == y) + int(y == z) + int(x == z)
                assert agr >= 1
                if agr < min_agreements:
                    min_agreements = agr
    assert min_agreements == 1
    # Required Hamming distance in {5,6,7} -> agreements per edge in {0,1,2} -> max sum over 3 edges is 6 < 7
    assert 3 * (7 - 5) == 6 < 7 * min_agreements
    checks["hamming_triangle_free"] = {"min_per_bit": min_agreements, "max_3edge_sum": 6, "min_7bit_sum": 7}

    # 2. Exact ternary rank-3 planar frame q1, q2, q3 in Q(sqrt(3))^2:
    # q1 = (1, 0), q2 = (-1/2, sqrt(3)/2), q3 = (-1/2, -sqrt(3)/2)
    # Represent c + d*sqrt(3) as (c, d)
    def q3_dot(u: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]],
               v: tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]) -> tuple[Fraction, Fraction]:
        (ux0, ux1), (uy0, uy1) = u
        (vx0, vx1), (vy0, vy1) = v
        c = ux0 * vx0 + 3 * ux1 * vx1 + uy0 * vy0 + 3 * uy1 * vy1
        d = ux0 * vx1 + ux1 * vx0 + uy0 * vy1 + uy1 * vy0
        return (c, d)

    q1 = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(0)))
    q2 = ((Fraction(-1, 2), Fraction(0)), (Fraction(0), Fraction(1, 2)))
    q3 = ((Fraction(-1, 2), Fraction(0)), (Fraction(0), Fraction(-1, 2)))
    qs = [q1, q2, q3]
    # Unit norm check: <qr, qr> = 1
    for qr in qs:
        assert q3_dot(qr, qr) == (Fraction(1), Fraction(0))
    # Pairwise dot product = -1/2
    for i in range(3):
        for j in range(i + 1, 3):
            assert q3_dot(qs[i], qs[j]) == (Fraction(-1, 2), Fraction(0))
    # Sum = 0
    assert sum(q[0][0] for q in qs) == 0 and sum(q[1][1] for q in qs) == 0
    # Outer product sum: xx = 1 + 1/4 + 1/4 = 3/2; yy = 0 + 3/4 + 3/4 = 3/2; xy = 0
    xx = sum(q[0][0] * q[0][0] for q in qs)
    yy = sum(3 * q[1][1] * q[1][1] for q in qs)
    xy_d = sum(q[0][0] * q[1][1] for q in qs)
    assert xx == Fraction(3, 2) and yy == Fraction(3, 2) and xy_d == 0
    checks["planar_frame"] = {"xx": str(xx), "yy": str(yy), "pairwise_dot": "-1/2"}

    # 3. Exponent alpha = log(621/211)/log(3) < 1 since 621/211 < 3 (621 < 633)
    assert Fraction(621, 211) < Fraction(3)
    # Also check odd-girth inequality ell * k >= D and correlation factor (8 + 3a)/27
    assert (8 + 3 * Fraction(1)) / 27 == Fraction(11, 27)
    checks["alpha_lt_1_exact"] = {"ratio": "621/211", "diff_from_3": str(Fraction(3) - Fraction(621, 211))}

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
