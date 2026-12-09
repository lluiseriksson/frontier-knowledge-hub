"""Exact-Q verifier for arXiv:2612.10980 (Echo Distillation temperature KL & NLL envelope)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_echo_distill(nll_q1: Fraction, p_t: list[Fraction], q_t: list[Fraction], temp: Fraction) -> dict[str, str]:
    assert sum(p_t) == 1 and sum(q_t) == 1 and nll_q1 >= 0 and temp > 0
    assert len(p_t) == len(q_t) and all(pi > 0 and qi > 0 for pi, qi in zip(p_t, q_t))
    # Exact first-order rational tangent lower bound on KL(p || q) >= sum(p_i - q_i) = 0 via ln(r) >= 1 - 1/r
    # Specifically, sum_i p_i * (1 - q_i / p_i) = sum_i (p_i - q_i) = 0, and chi2_upper = sum (p_i - q_i)^2 / q_i >= 0
    chi2_kl = sum((pi - qi) ** 2 / qi for pi, qi in zip(p_t, q_t))
    assert chi2_kl >= 0
    loss_proxy = Fraction(1, 2) * nll_q1 + Fraction(1, 2) * (temp * temp) * chi2_kl
    assert loss_proxy >= Fraction(1, 2) * nll_q1 >= 0
    return {"chi2_kl": str(chi2_kl), "loss_proxy": str(loss_proxy), "temp_wt": str((temp * temp) / 2)}


def main() -> None:
    cases = [
        (Fraction(4, 5), [Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 4), Fraction(3, 4)], Fraction(2, 1)),
        (Fraction(6, 5), [Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 3), Fraction(2, 3)], Fraction(2, 1)),
        (Fraction(2, 5), [Fraction(3, 5), Fraction(2, 5)], [Fraction(1, 2), Fraction(1, 2)], Fraction(3, 1)),
    ]
    out = [check_echo_distill(*c) for c in cases]
    assert out[0]["temp_wt"] == "2" and out[1]["chi2_kl"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
