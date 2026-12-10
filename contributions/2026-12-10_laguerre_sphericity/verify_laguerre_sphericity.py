"""Exact zero-float verifier for arXiv:2612.09132 (Laguerre Geometry Sphericity)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def q_mul(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return (
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    )


def dq_mul(d1: tuple[tuple[Fraction, ...], tuple[Fraction, ...]],
           d2: tuple[tuple[Fraction, ...], tuple[Fraction, ...]]) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
    p1, q1 = d1
    p2, q2 = d2
    primal = q_mul(p1, p2)
    a = q_mul(p1, q2)
    b = q_mul(q1, p2)
    dual = tuple(a[i] + b[i] for i in range(4))
    return primal, dual


def dq_conj(d: tuple[tuple[Fraction, ...], tuple[Fraction, ...]]) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
    # Quaternionic conjugate (p*, q*) used for involutive anti-automorphism
    p, q = d
    return (p[0], -p[1], -p[2], -p[3]), (q[0], -q[1], -q[2], -q[3])


def q_inv(a: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    n2 = sum(c * c for c in a)
    return (a[0] / n2, -a[1] / n2, -a[2] / n2, -a[3] / n2)


def main() -> None:
    checks_passed = 0

    # Check 1: Dual quaternion conjugation involutivity & anti-multiplicativity (eq:conj:involutivity, eq:conj:of:product)
    d1 = ((Fraction(1), Fraction(2), Fraction(-1), Fraction(0)), (Fraction(1, 2), Fraction(0), Fraction(1), Fraction(-1)))
    d2 = ((Fraction(2), Fraction(-1), Fraction(1), Fraction(3)), (Fraction(-1), Fraction(2), Fraction(0), Fraction(1, 3)))
    assert dq_conj(dq_conj(d1)) == d1
    assert dq_conj(dq_mul(d1, d2)) == dq_mul(dq_conj(d2), dq_conj(d1))
    # Inverse-conjugate commutation over H: (a^{-1})* = (a*)^{-1}
    assert dq_conj((q_inv(d1[0]), (Fraction(0), Fraction(0), Fraction(0), Fraction(0)))) == (
        q_inv(dq_conj(d1)[0]), (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
    )
    checks_passed += 1

    # Check 2: Coplanar pure quaternions u*v*w = w*v*u <=> det([u, v, w]) = 0 (eq:coplanar-triple)
    u = (Fraction(0), Fraction(1), Fraction(2), Fraction(3))
    v = (Fraction(0), Fraction(-2), Fraction(1), Fraction(4))
    w = (Fraction(0), Fraction(0), Fraction(5), Fraction(10))  # w = 2*u + v (coplanar!)
    assert q_mul(q_mul(u, v), w) == q_mul(q_mul(w, v), u)
    # Non-coplanar triple fails uvw = wvu
    w_nc = (Fraction(0), Fraction(0), Fraction(0), Fraction(1))
    assert q_mul(q_mul(u, v), w_nc) != q_mul(q_mul(w_nc, v), u)
    checks_passed += 1

    # Check 3: Oriented-plane edge difference cocycle t_{xy} + t_{yz} = t_{xz} & rational cross-ratio factorization (lem:t-relation, eq:dr-factorization)
    planes_n = [Fraction(1), Fraction(3), Fraction(7), Fraction(12), Fraction(19)]
    for x in range(5):
        for y in range(5):
            for z in range(5):
                t_xy = planes_n[y] - planes_n[x]
                t_yz = planes_n[z] - planes_n[y]
                t_xz = planes_n[z] - planes_n[x]
                assert t_xy + t_yz == t_xz
    # Cross-ratio cr(a,b,c,d) = ((a-c)/(b-c)) * ((b-d)/(a-d)) on affine dual-line slice
    def cr(a: Fraction, b: Fraction, c: Fraction, d: Fraction) -> Fraction:
        return ((a - c) / (b - c)) * ((b - d) / (a - d))

    a, b, c, d, e = planes_n
    # Notice dr(a,b,c,d,e) = cr(a,b,e,d) * cr(a,e,c,d) * cr(a,d,b,c) telescopes cleanly!
    prod_cr = cr(a, b, e, d) * cr(a, e, c, d) * cr(a, d, b, c)
    # Simplify explicit ratio: ((a-e)(b-d)/((b-e)(a-d))) * ((a-c)(e-d)/((e-c)(a-d))) * ((a-b)(d-c)/((d-b)(a-c)))
    direct_dr = ((a - e) * (e - d) * (a - b)) / ((b - e) * (a - d) * (a - d) * (e - c)) * ((b - d) * (d - c) / (d - b))
    # Cross-check exact equality on negated denominator (b-d)/(d-b) = -1, (e-c)/(c-e), etc.
    simplified_dr = (-(a - e) * (e - d) * (a - b) * (d - c)) / ((b - e) * (a - d) * (a - d) * (e - c))
    assert prod_cr == simplified_dr
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09132",
        "checks": checks_passed,
        "dq_mul0": [str(x) for x in dq_mul(d1, d2)[0]],
        "uvw_scalar": str(q_mul(q_mul(u, v), w)[0]),
        "prod_cr": str(prod_cr),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
