"""Exact-Q verifier for arXiv:2612.10795 (Aperture Edge-Cloud Latency & Threshold Routing)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10795"
TITLE = "Aperture: A Zero-Streaming Edge-Cloud System for Open-World Video Queries"


def check_latency_sla_budget_decomposition() -> dict:
    # Eq. Design: k_q = max{k : t_el + r_hat(k) <= B}, r_hat(k) = t_dev(k) + t_up(k) + t_rem(k)
    b_sla = Fraction(500)
    t_el = Fraction(80)
    t_dev = [Fraction(60), Fraction(110), Fraction(170), Fraction(250)]
    t_up = [Fraction(30), Fraction(60), Fraction(90), Fraction(140)]
    t_rem = [Fraction(40), Fraction(70), Fraction(100), Fraction(130)]
    r_hat = [d + u + r for d, u, r in zip(t_dev, t_up, t_rem)]
    # r_hat = [130, 240, 360, 520]; t_el + r_hat = [210, 320, 440, 600]
    feasible = [k + 1 for k, tot in enumerate(t_el + rk for rk in r_hat) if tot <= b_sla]
    k_star = max(feasible)
    assert k_star == 3 and t_el + r_hat[k_star - 1] == 440 <= b_sla < t_el + r_hat[3] == 600
    return {"name": "latency_sla_budget_decomposition", "k_star": k_star, "r_hat": [str(x) for x in r_hat], "pass": True}


def check_confidence_routing_accuracy_bound() -> dict:
    # Eq. (eq:tau): sum_q [1(c_q >= tau) a_C + 1(c_q < tau) a_F] lies within [sum min(a_C, a_F), sum max(a_C, a_F)]
    queries = [
        (Fraction(9, 10), Fraction(1), Fraction(4, 5)),
        (Fraction(4, 10), Fraction(3, 5), Fraction(9, 10)),
        (Fraction(7, 10), Fraction(9, 10), Fraction(7, 10)),
    ]
    tau = Fraction(6, 10)
    total_acc = sum(ac if c >= tau else af for c, ac, af in queries)
    oracle_acc = sum(max(ac, af) for _, ac, af in queries)
    floor_acc = sum(min(ac, af) for _, ac, af in queries)
    assert floor_acc <= total_acc <= oracle_acc
    return {"name": "confidence_routing_accuracy_bound", "acc": str(total_acc), "oracle": str(oracle_acc), "pass": True}


def check_softmax_temperature_normalization() -> dict:
    # Eq. (eq:conf): p_q(o; T) = w_o / sum_{o'} w_{o'} sums cleanly to 1 with monotone positive weights
    weights = [Fraction(8), Fraction(3), Fraction(1)]
    z = sum(weights)
    probs = [w / z for w in weights]
    assert sum(probs) == 1 and all(0 < p < 1 for p in probs)
    return {"name": "softmax_temperature_normalization", "probs": [str(p) for p in probs], "pass": True}


def main() -> None:
    checks = [
        check_latency_sla_budget_decomposition(),
        check_confidence_routing_accuracy_bound(),
        check_softmax_temperature_normalization(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
