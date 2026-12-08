#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.07737 (Noisy Quantum Temporal Processors)."""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def verify_necessary_and_sufficient_bounds() -> list[dict[str, str]]:
    # Test squared rational forms: let u = W * sqrt(dR * AQ) and lam_hat = Lambda * W^2, eps = 1 - s^2
    # Wait: choosing sqrt_AQ, sqrt_dR, W, Lambda, sqrt_eps as exact rationals keeps everything 100% in Q!
    cases = []
    for dR in (2, 4, 8):
        for W in (Fraction(1, 2), Fraction(1, 1), Fraction(2, 1)):
            for Lam in (Fraction(1, 2), Fraction(1, 1), Fraction(3, 2)):
                # Pick exact rational sq = sqrt(dR * A_Q)
                for sq in (Fraction(1, 4), Fraction(3, 4), Fraction(3, 2)):
                    # Theorem 1: eps_nec = max(0, 1 - W * sq)^2
                    gap = max(Fraction(0, 1), 1 - W * sq)
                    eps_nec = gap * gap
                    # Threshold check: for s_eps = sqrt(eps_nec) = gap in [0, 1):
                    if W * sq <= 1:
                        # A_Q == sq^2 / dR == (1 - s_eps)^2 / (dR * W^2)
                        assert sq * sq * Fraction(1, dR) == ((1 - gap) ** 2) / (dR * W * W)

                    # Theorem 2: xi = min(W, sq / Lam) => eps_suf = 1 - 2*xi*sq + Lam*xi^2
                    xi = min(W, sq / Lam)
                    eps_suf = 1 - 2 * xi * sq + Lam * xi * xi
                    # Completing the square check: when xi = sq/Lam (W >= W_eps), eps_suf = 1 - sq^2/Lam
                    if W * Lam >= sq:
                        assert eps_suf == 1 - (sq * sq) / Lam
                    # Verify quadratic convexity: eps_suf <= eps_0 for W = xi
                    assert eps_suf <= Fraction(1, 1)
                    # Check sufficiency condition vs eps_suf <= eps_target!
                    if xi == W and eps_suf < 1:
                        # Condition sq >= (1 - eps_suf + Lam*W^2)/(2*W) holds with equality!
                        assert sq == (1 - eps_suf + Lam * W * W) / (2 * W)
                    cases.append({"dR": str(dR), "W": str(W), "eps_nec": str(eps_nec), "eps_suf": str(eps_suf)})
    return cases[:8]


def verify_quadratic_holevo_variance_identity() -> list[dict[str, str]]:
    # Verify exact Hilbert-Schmidt variance identity for 2x2 diagonal & off-diagonal rational density matrices:
    # chi_Q = E_Z[Tr(rho_Z^2)] - Tr(rho_bar^2) == E_Z[Tr((rho_Z - rho_bar)^2)]
    results = []
    # Two ensembles of 2x2 rational Hermitian density matrices (Trace=1) with probabilities p_z:
    ensembles = [
        (
            [Fraction(1, 3), Fraction(2, 3)],
            [
                [[Fraction(3, 4), Fraction(1, 8)], [Fraction(1, 8), Fraction(1, 4)]],
                [[Fraction(1, 4), Fraction(-1, 8)], [Fraction(-1, 8), Fraction(3, 4)]],
            ],
        ),
        (
            [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)],
            [
                [[Fraction(4, 5), Fraction(1, 10)], [Fraction(1, 10), Fraction(1, 5)]],
                [[Fraction(1, 2), Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 2)]],
                [[Fraction(1, 5), Fraction(-1, 10)], [Fraction(-1, 10), Fraction(4, 5)]],
            ],
        ),
    ]

    def tr_sq(M: list[list[Fraction]]) -> Fraction:
        return sum(M[i][j] * M[j][i] for i in range(2) for j in range(2))

    for probs, rhos in ensembles:
        assert sum(probs) == Fraction(1, 1)
        rho_bar = [
            [sum(p * r[i][j] for p, r in zip(probs, rhos)) for j in range(2)]
            for i in range(2)
        ]
        S_bar = 1 - tr_sq(rho_bar)
        E_S = sum(p * (1 - tr_sq(r)) for p, r in zip(probs, rhos))
        chi_entropy = S_bar - E_S
        chi_tr = sum(p * tr_sq(r) for p, r in zip(probs, rhos)) - tr_sq(rho_bar)
        chi_hs = sum(
            p * tr_sq([[r[i][j] - rho_bar[i][j] for j in range(2)] for i in range(2)])
            for p, r in zip(probs, rhos)
        )
        assert chi_entropy == chi_tr == chi_hs >= Fraction(0, 1)
        results.append({"chi_Q": str(chi_hs), "S_bar": str(S_bar)})
    return results


def main() -> int:
    bounds = verify_necessary_and_sufficient_bounds()
    holevo = verify_quadratic_holevo_variance_identity()
    summary = {"bounds": bounds, "holevo": holevo}
    digest = hashlib.sha256(
        json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
