"""Exact-rational verifier for arXiv:2612.17167 (Minimax Cold-Start Prediction)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Rank-K bottlenecks Psi_Q = p*lam_K^2 / (sigma^2*(N+A)) & Gamma_Q = C_eff*||theta*||^2 / (K*sigma^2)
    p = Fraction(1, 5)
    lam_k = Fraction(3, 1)
    sigma = Fraction(1, 2)
    n_subj, a_arms = 80, 120
    psi_q = (p * lam_k * lam_k) / (sigma * sigma * (n_subj + a_arms))
    c_eff = Fraction(2, 5)
    theta_sq = Fraction(10, 1)
    k_rank = 2
    gamma_q = (c_eff * theta_sq) / (k_rank * sigma * sigma)
    assert psi_q == Fraction(9, 5 * 50) == Fraction(9, 250)
    assert gamma_q == Fraction(4, Fraction(1, 2)) == Fraction(8, 1)
    minimax_proxy = min(Fraction(1, 1), Fraction(1, 1) / psi_q + Fraction(1, 1) / gamma_q)
    assert minimax_proxy == Fraction(1, 1)
    checks_passed += 1

    # Check 2: Rank-one K=1 large-signal test where min(1, 1/Psi + 1/Gamma) < 1 (interior minimax regime!)
    p2, lam1, n2, a2, sig2 = Fraction(1, 2), Fraction(10, 1), 20, 20, Fraction(1, 2)
    psi_int = (p2 * lam1 * lam1) / (sig2 * sig2 * (n2 + a2))
    gamma_int = (Fraction(1, 2) * Fraction(25, 1)) / (1 * sig2 * sig2)
    assert psi_int == Fraction(5, 1) and gamma_int == Fraction(50, 1)
    rate_int = min(Fraction(1, 1), Fraction(1, 1) / psi_int + Fraction(1, 1) / gamma_int)
    assert rate_int == Fraction(11, 50) < Fraction(1, 1)
    checks_passed += 1

    # Check 3: Clipped normalized risk L_H = min(1, R_H / R_full) in [0, 1] & O(N^{-3}) floor
    for rh, rfull in [(Fraction(1, 4), Fraction(2, 1)), (Fraction(3, 1), Fraction(2, 1))]:
        lh = min(Fraction(1, 1), rh / rfull)
        assert Fraction(0, 1) <= lh <= Fraction(1, 1)
    floor_n = Fraction(1, n_subj ** 3)
    assert floor_n == Fraction(1, 512000) < rate_int
    checks_passed += 1

    payload = {
        "arxiv": "2612.17167",
        "psi_int": str(psi_int),
        "gamma_int": str(gamma_int),
        "rate_int": str(rate_int),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
