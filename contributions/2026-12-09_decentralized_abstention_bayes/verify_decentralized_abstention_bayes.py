"""Exact-Q verifier for arXiv:2612.10746 (Decentralized Multi-Agent Abstention Bayes Posterior)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10746"
TITLE = "Can't Be Done or Can't Do? Attributing Abstention in Decentralized Heterogeneous Multi-Agent Systems"


def check_bayes_posterior_odds_update() -> dict:
    # Eq. (eq:post): pi_j = rho * L1 / (rho * L1 + (1 - rho) * L0) in [0, 1]
    # Exact posterior shift: pi_j - rho = rho * (1 - rho) * (L1 - L0) / (rho*L1 + (1-rho)*L0)
    rho = Fraction(1, 3)
    l1, l0 = Fraction(4, 5), Fraction(2, 5)
    den = rho * l1 + (Fraction(1) - rho) * l0
    post = (rho * l1) / den
    shift = (rho * (Fraction(1) - rho) * (l1 - l0)) / den
    assert post - rho == shift > 0
    assert Fraction(0) < rho < post < Fraction(1)
    return {"name": "bayes_posterior_odds_update", "post": str(post), "shift": str(shift), "pass": True}


def check_report_channel_informativeness() -> dict:
    # Eq. (eq:report): P(S=1|A=1, Z=1) = 1 - eta1, P(S=1|A=1, Z=0) = eta0
    eta1, eta0 = Fraction(1, 10), Fraction(3, 20)
    tp, fp = Fraction(1) - eta1, eta0
    assert tp > fp
    assert (tp - fp) == Fraction(1) - eta1 - eta0 == Fraction(3, 4) > 0
    return {"name": "report_channel_informativeness", "sep": str(tp - fp), "pass": True}


def check_expected_value_of_information_invite() -> dict:
    # Eq. (eq:invite): B_j(h) = sum_o P(o) * Gamma(D union {o}) - Gamma(D) >= 0 by convexity/submodularity of entropy drop
    gam_curr = Fraction(2, 3)
    branches = [(Fraction(1, 2), Fraction(4, 5)), (Fraction(1, 2), Fraction(7, 10))]
    e_after = sum(p * g for p, g in branches)
    b_gain = e_after - gam_curr
    assert b_gain == Fraction(1, 12) > 0
    return {"name": "expected_value_of_information_invite", "b_gain": str(b_gain), "pass": True}


def main() -> None:
    checks = [
        check_bayes_posterior_odds_update(),
        check_report_channel_informativeness(),
        check_expected_value_of_information_invite(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
