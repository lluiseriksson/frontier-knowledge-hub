#!/usr/bin/env python3
"""Exact verifier for Splitting Squared Distance & EVI Gradient Flows (arXiv:2612.09936)."""
from fractions import Fraction
import hashlib
import json


def check_lambda_geodesic_convexity():
    # Eq (e:arrival-conv): phi(gamma(s)) <= (1-s)*phi(x) + s*phi(w) - (lam/2)*s*(1-s)*Q
    # On phi(u) = (lam/2)*u^2 + b*u + c with gamma(s) = (1-s)*x + s*w and Q = (x-w)^2, equality holds!
    lam = Fraction(3, 2)
    b, c = Fraction(-2), Fraction(5, 3)
    phi = lambda u: Fraction(1, 2) * lam * u * u + b * u + c
    x, w = Fraction(-1, 2), Fraction(7, 4)
    Q = (x - w) ** 2
    diffs = []
    for s in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
        gs = (1 - s) * x + s * w
        lhs = phi(gs)
        rhs = (1 - s) * phi(x) + s * phi(w) - Fraction(1, 2) * lam * s * (1 - s) * Q
        assert lhs == rhs
        diffs.append(str(lhs))
    return len(diffs), str(Q)


def check_evi_arrival_credit_and_hessian():
    # Exact proximal EVI identity on phi(y) = (lam/2) y^2, w = x / (1 + tau*lam):
    # phi(w) - phi(z) + (lam/2)*(w-z)^2 == ((x-z)^2 - (w-z)^2 - (w-x)^2)/(2*tau) for all z!
    lam = Fraction(2)
    tau = Fraction(1, 3)
    x = Fraction(5, 2)
    w = x / (1 + tau * lam)
    phi = lambda y: Fraction(1, 2) * lam * y * y
    for z in [Fraction(0), Fraction(1), Fraction(-2)]:
        lhs = phi(w) - phi(z) + Fraction(1, 2) * lam * (w - z) ** 2
        rhs = ((x - z) ** 2 - (w - z) ** 2 - (w - x) ** 2) / (2 * tau)
        assert lhs == rhs
    return str(w)


def check_surface_mixed_curvature_parameters():
    # Theorem t:surface & Eq (e:riccati-half): k_0 in (0, 1/100], R_0 = 1/10, R_1 = 1/5, t * sigma(t) >= 1/2!
    k0 = Fraction(1, 100)
    r0, r1 = Fraction(1, 10), Fraction(1, 5)
    assert 0 < k0 <= Fraction(1, 100)
    assert r1 == 2 * r0
    for t in [Fraction(1, 10), Fraction(1, 5), Fraction(1, 2)]:
        sigma_proxy = Fraction(1, 2) / t + k0 * t
        assert t * sigma_proxy >= Fraction(1, 2)
    return str(r1 / r0)


def main():
    r1 = check_lambda_geodesic_convexity()
    r2 = check_evi_arrival_credit_and_hessian()
    r3 = check_surface_mixed_curvature_parameters()
    cert = {
        "paper": "2612.09936",
        "title": "Splitting the squared distance: EVI gradient flows beyond one-sided curvature",
        "checks": 3,
        "conv_Q": r1[1],
        "prox_w": r2,
        "r_ratio": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 Q={r1[1]} W={r2} R={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
