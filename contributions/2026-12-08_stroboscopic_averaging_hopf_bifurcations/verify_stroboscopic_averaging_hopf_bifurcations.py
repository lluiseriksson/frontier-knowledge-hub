"""Exact zero-float verifier for arXiv:2612.11661 (Bifurcations in stroboscopic Poincare averaging)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Complex eigenvalue modulus expansion (eq:4thmNH->NS, ArtigoHopfAveraging.tex line 415):
    # eta_j(eps) = 1 + eps^l * (alpha_j + i * beta_j)
    # |eta_j(eps)|^2 = (1 + eps^l * alpha)^2 + (eps^l * beta)^2 = 1 + 2*eps^l*alpha + eps^{2l}*(alpha^2 + beta^2)
    for l_ord in [1, 2, 3]:
        eps = Fraction(1, 5)
        eps_l = eps ** l_ord
        for alpha, beta in [(Fraction(0), Fraction(2)), (Fraction(-1, 2), Fraction(3, 2)), (Fraction(1, 3), Fraction(1))]:
            lhs = (1 + eps_l * alpha) ** 2 + (eps_l * beta) ** 2
            rhs = 1 + 2 * eps_l * alpha + (eps_l ** 2) * (alpha ** 2 + beta ** 2)
            assert lhs == rhs
            # For purely imaginary eigenvalues (alpha = 0, beta > 0), |eta|^2 = 1 + eps^{2l} beta^2 > 1
            if alpha == 0:
                assert lhs > 1
            checks += 1

    # 2. Odd-d canonical unfolding topological sign equivalence (Theorem thm:mainA, lines 267-268):
    # For odd d: F_+(y, alpha) = y + y^{d+1} + sum_{j=0}^{d-1} alpha_j y^j.
    # Substituting y' = -y and alpha'_j = (-1)^{j+1} alpha_j gives:
    # -F_+(-y', alpha) = y' - (y')^{d+1} + sum alpha'_j (y')^j (because d+1 is even -> (-y')^{d+1} = +(y')^{d+1})!
    for d in [1, 3, 5]:
        assert d % 2 == 1 and (d + 1) % 2 == 0
        alphas = [Fraction(k + 1, 3) for k in range(d)]
        alphas_prime = [((-1) ** (j + 1)) * alphas[j] for j in range(d)]
        for y_val in [Fraction(-3, 2), Fraction(1, 2), Fraction(2)]:
            y = -y_val  # y = -y'
            f_plus_neg = y + (y ** (d + 1)) + sum(alphas[j] * (y ** j) for j in range(d))
            # Check -(f_plus_neg) equals y_val - y_val^{d+1} + sum alpha'_j y_val^j!
            rhs = y_val - (y_val ** (d + 1)) + sum(alphas_prime[j] * (y_val ** j) for j in range(d))
            assert -f_plus_neg == rhs
            checks += 1
    results["odd_d_unfolding_conjugacy_checked"] = [1, 3, 5]

    # 3. Truncated normalized displacement order m = min(l, k + 1) (Theorem thm:mainC, line 312):
    # Verify order window 0 <= j <= m - 1 nonempty whenever l >= 1 and k >= 0
    for l_ord in range(1, 6):
        for k_trunc in range(0, 6):
            m = min(l_ord, k_trunc + 1)
            assert 1 <= m <= l_ord
            assert len(range(m)) == m
            checks += 1

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
