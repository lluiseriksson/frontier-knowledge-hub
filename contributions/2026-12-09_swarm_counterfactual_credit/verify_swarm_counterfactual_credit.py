"""Exact-Q verifier for arXiv:2612.10834 (Counterfactual Credit for Swarm Communication)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10834"
TITLE = "How to Train Your Swarm: Counterfactual Credit for Scalable Communication"


def check_baseline_orthogonality_equivalence() -> dict:
    # Eqs. (eq:cmr)-(eq:cmr-equivalence): C_k = E[r_{-k} | x, m^{1:t}] - b_k(x, m^{<t}, m_{-k}^t)
    # Zero score expectation sum_m pi(m) * s(m) = 0 implies E[s_k * b_k] = 0 => E[s_k * C_k] == E[s_k * r_{-k}]
    probs = [Fraction(1, 3), Fraction(1, 2), Fraction(1, 6)]
    assert sum(probs) == 1
    # Discrete zero-mean score vectors s(m) satisfying sum_m pi(m) * s(m) = 0: e.g. [1, -1/2, -1/2] -> 1/3 - 1/4 - 1/12 = 0
    scores = [Fraction(1), Fraction(-1, 2), Fraction(-1, 2)]
    assert sum(p * s for p, s in zip(probs, scores)) == 0
    r_minus_k = [Fraction(4), Fraction(2), Fraction(-1)]
    b_k = Fraction(7, 3)  # any constant baseline independent of agent k's own message m_k^t
    e_raw = sum(p * s * r for p, s, r in zip(probs, scores, r_minus_k))
    e_cf = sum(p * s * (r - b_k) for p, s, r in zip(probs, scores, r_minus_k))
    e_base = sum(p * s * b_k for p, s in zip(probs, scores))
    assert e_base == 0 and e_cf == e_raw
    return {"name": "baseline_orthogonality_equivalence", "grad": str(e_cf), "pass": True}


def check_loo_counterfactual_sum_zero() -> dict:
    # Eq. (eq:cmr-loo): C_hat_{i,k} = r_{i,-k} - 1/(N-1) * sum_{l != i} r_{l,-k}
    # Property: sum_i C_hat_{i,k} == 0 AND C_hat_{i,k} = (N / (N-1)) * (r_{i,-k} - r_mean)
    r_vals = [Fraction(3), Fraction(5), Fraction(1), Fraction(7)]
    n = len(r_vals)
    r_mean = sum(r_vals) / n
    c_loo = [r_vals[i] - (sum(r_vals) - r_vals[i]) / (n - 1) for i in range(n)]
    assert sum(c_loo) == 0
    for i in range(n):
        assert c_loo[i] == Fraction(n, n - 1) * (r_vals[i] - r_mean)
    return {"name": "loo_counterfactual_sum_zero", "c_loo": [str(x) for x in c_loo], "pass": True}


def check_counterfactual_variance_reduction() -> dict:
    # Subtracting optimal constant baseline reduces mean squared advantage: sum (r_i - r_mean)^2 <= sum r_i^2
    r_vals = [Fraction(3), Fraction(5), Fraction(1), Fraction(7)]
    r_mean = sum(r_vals) / len(r_vals)
    raw_sq = sum(r * r for r in r_vals)
    centered_sq = sum((r - r_mean) ** 2 for r in r_vals)
    assert raw_sq - centered_sq == len(r_vals) * (r_mean ** 2) > 0
    return {"name": "counterfactual_variance_reduction", "diff": str(raw_sq - centered_sq), "pass": True}


def main() -> None:
    checks = [
        check_baseline_orthogonality_equivalence(),
        check_loo_counterfactual_sum_zero(),
        check_counterfactual_variance_reduction(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
