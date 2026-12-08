"""Exact zero-float verifier for arXiv:2612.11593 (Prestrained Isogeometric Cables)."""

from fractions import Fraction
import hashlib
import json


def dot3(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> Fraction:
    return sum((x * y for x, y in zip(a, b)), Fraction(0))


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # 1. Isochoric first invariant I_1(lam) - 3 = (lam - 1)^2 (lam + 2) / lam >= 0
    for lam in (Fraction(1, 2), Fraction(4, 5), Fraction(1), Fraction(6, 5), Fraction(3, 2), Fraction(2)):
        i1 = lam * lam + Fraction(2) / lam
        excess = i1 - Fraction(3)
        factored = ((lam - 1) ** 2 * (lam + 2)) / lam
        assert excess == factored >= Fraction(0)
        if lam == Fraction(1):
            assert excess == Fraction(0)
        else:
            assert excess > Fraction(0)
        # Incompressible determinant J^2 = lam1^2 * (lam2^2)^2 = lam^2 * (1/lam)^2 = 1
        j_sq = (lam ** 2) * (Fraction(1) / lam) * (Fraction(1) / lam)
        assert j_sq == Fraction(1)
        checks += 1
    transcript.append("incompressible_i1_bounds:ok")

    # 2. Covariant metric strain & exact Green-Lagrange stretch relation lam^2 = 1 + 2 g0^{-1} E_11
    g0_vec = (Fraction(2), Fraction(1), Fraction(0))
    g0_11 = dot3(g0_vec, g0_vec)  # = 5
    g0_inv = Fraction(1) / g0_11
    disp_cases = (
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(1, 2), Fraction(1, 4), Fraction(0)),
        (Fraction(-1, 5), Fraction(2, 5), Fraction(1, 3)),
        (Fraction(1), Fraction(-1, 2), Fraction(1, 2)),
    )
    for dw in disp_cases:
        g1 = tuple(a + b for a, b in zip(g0_vec, dw))
        g11 = dot3(g1, g1)
        e11 = Fraction(1, 2) * (g11 - g0_11)
        lam_sq_metric = g11 * g0_inv
        lam_sq_strain = Fraction(1) + 2 * g0_inv * e11
        assert lam_sq_metric == lam_sq_strain > Fraction(0)
        # Second-variation quadratic expansion: E11(g0 + dw) - E11(g0) = g0.dw + 1/2 ||dw||^2
        assert e11 == dot3(g0_vec, dw) + Fraction(1, 2) * dot3(dw, dw)
        checks += 1
    transcript.append("green_lagrange_variation:ok")

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
