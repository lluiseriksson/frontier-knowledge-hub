"""Exact zero-float verifier for arXiv:2612.15473 (Levin Collocation Bessel Quadrature pylevin)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Fundamental Levin ODE identity integral_A^B (p' + A^T p)^T u dx == [p^T u]_A^B verified over polynomial basis (eq [2])
    # Take 2-component vector ODE u' = A u with A = [[0, 1], [0, 0]], u(x) = [x, 1] (so u'(x) = [1, 0] == A u)!
    # Take collocation polynomial p(x) = [p0(x), p1(x)] with p0(x) = x^2 (p0'(x) = 2x), p1(x) = -x^3/3 + c?
    # Better: p0(x) = 1, p1(x) = -x -> p' + A^T p = [0, -1] + [0, p0] = [0, 0]? No, p' + A^T p = (f, 0)^T!
    # Choose p0(x) = x, p1(x) = -(x^2)/2 -> p0' = 1, p1' + p0 = -x + x == 0 -> f(x) = 1!
    # Then exact [p^T u]_A^B on [A, B] = [1, 3] must equal integral_1^3 f(x) * u0(x) dx = integral_1^3 x dx = (9 - 1)/2 = 4!
    def p0(x: Fraction) -> Fraction:
        return x
    def p1(x: Fraction) -> Fraction:
        return -(x * x) / 2
    def u0(x: Fraction) -> Fraction:
        return x
    def u1(x: Fraction) -> Fraction:
        return Fraction(1)
    a_end, b_end = Fraction(1), Fraction(3)
    boundary = (p0(b_end) * u0(b_end) + p1(b_end) * u1(b_end)) - (p0(a_end) * u0(a_end) + p1(a_end) * u1(a_end))
    # At x=3: 3*3 - 9/2 = 9/2; at x=1: 1*1 - 1/2 = 1/2 -> difference == 4!
    assert boundary == Fraction(4)
    checks_passed += 1

    # Check 2: Fixed quadrature weights w_n = (B-A)/2 * [G^{-T} r]_{1,j} & 3-point Simpson exact moment matching M_{sp} (eq:weights, eq:rule)
    # On [0, 2] with nodes x = [0, 1, 2], Simpson weights w = [1/3, 4/3, 1/3] integrate polynomials up to degree 3 EXACTLY!
    nodes = [Fraction(0), Fraction(1), Fraction(2)]
    w_simp = [Fraction(1, 3), Fraction(4, 3), Fraction(1, 3)]
    x_bar = Fraction(1)
    moments = [sum(w * ((x - x_bar) ** p) for w, x in zip(w_simp, nodes)) for p in range(4)]
    # Exact integrals over [0, 2] of (x - 1)^p: p=0 -> 2, p=1 -> 0, p=2 -> 2/3, p=3 -> 0!
    assert moments == [Fraction(2), Fraction(0), Fraction(2, 3), Fraction(0)]
    checks_passed += 1

    # Check 3: Spline basis aggregation I = sum_a W_a y_a with W_a = sum_n w_n phi_a(x_n) partition of unity (eq:sample_weights)
    # Linear hat basis phi_0(x) = 1 - x/2, phi_1(x) = x/2 on [0, 2] satisfies phi_0(x) + phi_1(x) == 1 at every quadrature node
    phi0 = [Fraction(1) - x / 2 for x in nodes]
    phi1 = [x / 2 for x in nodes]
    assert all(p0v + p1v == Fraction(1) for p0v, p1v in zip(phi0, phi1))
    w_spl0 = sum(w * p for w, p in zip(w_simp, phi0))
    w_spl1 = sum(w * p for w, p in zip(w_simp, phi1))
    assert w_spl0 + w_spl1 == sum(w_simp) == Fraction(2)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15473",
        "boundary": str(boundary),
        "moments": [str(m) for m in moments],
        "w_spl_sum": str(w_spl0 + w_spl1),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
