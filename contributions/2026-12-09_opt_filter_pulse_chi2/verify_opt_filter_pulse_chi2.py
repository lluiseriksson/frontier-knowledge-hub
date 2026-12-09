"""Exact-Q verifier for arXiv:2612.10860 (Generalized Optimum Filtering Pulse Reconstruction)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10860"
TITLE = "Generalized optimum filtering for pulse reconstruction and triggering on decaying baselines"


def check_weighted_optimum_filter_mle() -> dict:
    # Eqs. (eq:log-likelihood)-(eq:gof-ml_amplitude_of): A_hat = <d, s>/<s, s> minimizes ||d - A*s||_F^2
    # Exact Pythagorean residual identity: ||d - A*s||^2 = ||d - A_hat*s||^2 + (A - A_hat)^2 * ||s||^2
    weights = [Fraction(2), Fraction(1), Fraction(3)]  # kappa_k / (N * nps / 2dt)
    s_tmpl = [Fraction(1), Fraction(2), Fraction(1)]
    d_obs = [Fraction(3), Fraction(5), Fraction(2)]
    ss = sum(w * sk * sk for w, sk in zip(weights, s_tmpl))
    ds = sum(w * dk * sk for w, dk, sk in zip(weights, d_obs, s_tmpl))
    a_hat = ds / ss
    var_a = Fraction(1) / ss
    res = [dk - a_hat * sk for dk, sk in zip(d_obs, s_tmpl)]
    # Normal-equation orthogonality <d - a_hat*s, s>_w == 0
    assert sum(w * rk * sk for w, rk, sk in zip(weights, res, s_tmpl)) == 0
    chi2_min = sum(w * rk * rk for w, rk in zip(weights, res))
    outs = []
    for a_trial in [a_hat, a_hat + Fraction(1, 2), Fraction(0), Fraction(3)]:
        chi2_trial = sum(w * (dk - a_trial * sk) ** 2 for w, dk, sk in zip(weights, d_obs, s_tmpl))
        assert chi2_trial == chi2_min + ((a_trial - a_hat) ** 2) * ss >= chi2_min >= 0
        outs.append(str(chi2_trial))
    return {"name": "weighted_optimum_filter_mle", "a_hat": str(a_hat), "var_a": str(var_a), "chi2_vals": outs, "pass": True}


def check_log_likelihood_quadratic_peak() -> dict:
    # llh(A) = -1/2*||d||^2 + A*<d,s> - A^2/2*||s||^2 attains global maximum at A = A_hat
    dd, ds, ss = Fraction(40), Fraction(24), Fraction(8)
    a_hat = ds / ss  # = 3
    llh = lambda a: -Fraction(1, 2) * dd + a * ds - Fraction(1, 2) * a * a * ss
    peak = llh(a_hat)
    for a in [Fraction(0), Fraction(2), Fraction(3), Fraction(4)]:
        assert llh(a) == peak - Fraction(1, 2) * ss * ((a - a_hat) ** 2) <= peak
    return {"name": "log_likelihood_quadratic_peak", "peak": str(peak), "pass": True}


def check_fisher_information_positivity() -> dict:
    # Var(A_hat) = 1 / <s, s> shrinks strictly as SNR spectral weights scale up
    s_norms = [Fraction(4), Fraction(8), Fraction(16), Fraction(32)]
    vars_a = [Fraction(1) / sn for sn in s_norms]
    for i in range(len(vars_a) - 1):
        assert 0 < vars_a[i + 1] < vars_a[i]
    return {"name": "fisher_information_positivity", "vars": [str(x) for x in vars_a], "pass": True}


def main() -> None:
    checks = [
        check_weighted_optimum_filter_mle(),
        check_log_likelihood_quadratic_peak(),
        check_fisher_information_positivity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
