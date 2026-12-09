"""Exact-Q verifier for arXiv:2612.10937 (JudgeFolio Cantelli & Portfolio Bounds)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10937"
TITLE = "JudgeFolio: Weighting LLM Judges Like a Portfolio with Training Priors Across Labeling Budgets"


def check_cantelli_tail_bound() -> dict:
    # Eq. (eq:A.1): sig^2 / (sig^2 + (mu - h)^2) in (0, 1]
    cases = [
        {"sig2": Fraction(1, 4), "mu": Fraction(3, 5), "h": Fraction(1, 5)},
        {"sig2": Fraction(9, 16), "mu": Fraction(4, 5), "h": Fraction(2, 5)},
        {"sig2": Fraction(1, 9), "mu": Fraction(1, 2), "h": Fraction(1, 2)},
    ]
    bounds = []
    for c in cases:
        gap2 = (c["mu"] - c["h"]) ** 2
        b = c["sig2"] / (c["sig2"] + gap2)
        assert 0 < b <= 1
        if gap2 > 0:
            assert b < 1
        bounds.append(str(b))
    return {"name": "cantelli_tail_bound", "bounds": bounds, "pass": True}


def check_posterior_precision_blend() -> dict:
    # Eq. (eq:A.3): E[mu_j | hat_mu, hat_g] = (hat_mu/v_j + mu_0/v_0) / (1/v_j + 1/v_0)
    trials = [
        {"mu_hat": Fraction(7, 10), "v_j": Fraction(1, 10), "mu_0": Fraction(1, 2), "v_0": Fraction(1, 5)},
        {"mu_hat": Fraction(2, 5), "v_j": Fraction(1, 8), "mu_0": Fraction(4, 5), "v_0": Fraction(1, 4)},
    ]
    outs = []
    for t in trials:
        pj, p0 = Fraction(1) / t["v_j"], Fraction(1) / t["v_0"]
        post = (t["mu_hat"] * pj + t["mu_0"] * p0) / (pj + p0)
        lo, hi = min(t["mu_hat"], t["mu_0"]), max(t["mu_hat"], t["mu_0"])
        assert lo <= post <= hi
        outs.append(str(post))
    return {"name": "posterior_precision_blend", "posteriors": outs, "pass": True}


def check_tangency_linear_tilt_sum() -> dict:
    # Prop. 1: w* = (1/p) * (1 + lam * zs(mu)) preserves unit sum whenever sum(zs) = 0
    zs_list = [
        [Fraction(-3, 2), Fraction(1, 2), Fraction(1)],
        [Fraction(-2), Fraction(-1), Fraction(1), Fraction(2)],
    ]
    lam = Fraction(3, 7)
    sums = []
    for zs in zs_list:
        assert sum(zs) == 0
        p = len(zs)
        w = [Fraction(1, p) * (1 + lam * z) for z in zs]
        assert sum(w) == 1
        sums.append(str(sum(w)))
    return {"name": "tangency_linear_tilt_sum", "sums": sums, "pass": True}


def main() -> None:
    checks = [
        check_cantelli_tail_bound(),
        check_posterior_precision_blend(),
        check_tangency_linear_tilt_sum(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
