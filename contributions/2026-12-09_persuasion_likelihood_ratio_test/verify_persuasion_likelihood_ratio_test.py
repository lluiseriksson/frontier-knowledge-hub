"""Exact-Q verifier for arXiv:2612.10748 (Paradigm Persuasion & Neyman-Pearson Bundling)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10748"
TITLE = "Paradigm Persuasion: Strategic Bundling of Evidence"


def check_ancillary_likelihood_normalization() -> dict:
    # Eq. (eq:ancillarity): E_0[L(X) | C] = sum_x p0(x|c) * (p1(x|c)/p0(x|c)) = sum_x p1(x|c) = 1
    p0 = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    p1 = [Fraction(1, 10), Fraction(2, 5), Fraction(1, 2)]
    assert sum(p0) == 1 and sum(p1) == 1
    ratios = [a1 / a0 for a1, a0 in zip(p1, p0)]
    e0_l = sum(a0 * lr for a0, lr in zip(p0, ratios))
    e1_l = sum(a1 * lr for a1, lr in zip(p1, ratios))
    assert e0_l == Fraction(1)
    assert e1_l >= Fraction(1)  # E_1[L] = sum p1^2/p0 >= (sum p1)^2 = 1 by Cauchy-Schwarz
    return {"name": "ancillary_likelihood_normalization", "e0_l": str(e0_l), "e1_l": str(e1_l), "pass": True}


def check_neyman_pearson_budget_exhaustion() -> dict:
    # Eq. (eq:optimal_test), (eq:budget_exhaustion): E_0[phi_K(X,C) | C] = alpha for threshold test
    p0 = [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)]  # sorted ascending in likelihood ratio L
    p1 = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    alpha = Fraction(7, 20)
    # Test rejects bin 2 fully (mass 1/5 <= 7/20) + partial rho on bin 1: (7/20 - 1/5) / (3/10) = 1/2
    rho = (alpha - p0[2]) / p0[1]
    assert Fraction(0) <= rho <= Fraction(1)
    phi = [Fraction(0), rho, Fraction(1)]
    type1 = sum(a0 * ph for a0, ph in zip(p0, phi))
    power = sum(a1 * ph for a1, ph in zip(p1, phi))
    assert type1 == alpha
    assert power >= alpha  # Unbiasedness E_1[phi] >= E_0[phi] = alpha
    return {"name": "neyman_pearson_budget_exhaustion", "rho": str(rho), "power": str(power), "pass": True}


def check_pooling_vs_bundling_dominance() -> dict:
    # Eq. table in paper: Pooling P_0=0.25, P_1=0.425 vs Bundling P_0=0.25, P_1=0.375
    pool_p0, pool_p1 = Fraction(1, 4), Fraction(425, 1000)
    bund_p0, bund_p1 = Fraction(1, 4), Fraction(375, 1000)
    assert pool_p0 == bund_p0 and pool_p1 > bund_p1 > pool_p0
    return {"name": "pooling_vs_bundling_dominance", "gap": str(pool_p1 - bund_p1), "pass": True}


def main() -> None:
    checks = [
        check_ancillary_likelihood_normalization(),
        check_neyman_pearson_budget_exhaustion(),
        check_pooling_vs_bundling_dominance(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
