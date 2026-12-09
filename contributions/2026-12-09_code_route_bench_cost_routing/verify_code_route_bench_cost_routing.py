#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10245 (CodeRouteBench:
A Quality-Constrained Benchmark for Cost-Optimal Model Routing in Coding Assistants).
"""

import hashlib
import json
from fractions import Fraction


def routing_cost(p_in: Fraction, p_out: Fraction, b: Fraction, t_in: int, t_out: int) -> Fraction:
    return p_in * t_in + p_out * t_out + b


def main() -> None:
    # 1. Exact token cost calculation and oracle optimal router m*(x) over A(x) containing fallback m_0
    t_in = 1200
    models = {
        "m0_flagship": (Fraction(3, 1000), Fraction(15, 1000), Fraction(1, 200), 800, 1),
        "m1_mid": (Fraction(1, 1000), Fraction(4, 1000), Fraction(1, 500), 750, 1),
        "m2_small_accept": (Fraction(1, 4000), Fraction(1, 1000), Fraction(0), 600, 1),
        "m3_tiny_reject": (Fraction(1, 8000), Fraction(1, 2000), Fraction(0), 400, 0),
    }
    costs = {k: routing_cost(v[0], v[1], v[2], t_in, v[3]) for k, v in models.items()}
    acceptable = {k: v for k, v in models.items() if k == "m0_flagship" or v[4] == 1}
    assert "m0_flagship" in acceptable and "m3_tiny_reject" not in acceptable
    m_star = min(acceptable, key=lambda k: costs[k])
    assert m_star == "m2_small_accept"
    assert costs[m_star] <= costs["m0_flagship"]

    # 2. Exact Quality-Constrained Optimization feasibility eq:objective and CORate bounds
    #    E[c(R(x), x)] s.t. P[R(x) not in A(x)] <= tau
    dataset = [
        ("m2_small_accept", "m2_small_accept", True, costs["m2_small_accept"]),
        ("m1_mid", "m1_mid", True, costs["m1_mid"]),
        ("m3_tiny_reject", "m2_small_accept", False, costs["m3_tiny_reject"]),
        ("m0_flagship", "m0_flagship", True, costs["m0_flagship"]),
        ("m2_small_accept", "m2_small_accept", True, costs["m2_small_accept"]),
    ]
    n = len(dataset)
    co_rate = Fraction(sum(1 for pred, opt, _, _ in dataset if pred == opt), n)
    fail_rate = Fraction(sum(1 for _, _, acc, _ in dataset if not acc), n)
    tau = Fraction(1, 4)
    assert co_rate == Fraction(4, 5) and 0 <= co_rate <= 1
    assert fail_rate == Fraction(1, 5) <= tau
    avg_cost = sum(c for _, _, _, c in dataset) / n

    # 3. Oracle cost saving relative to unconditional flagship m0 routing
    flagship_cost = costs["m0_flagship"]
    assert avg_cost < flagship_cost

    cert = {
        "arxiv": "2612.10245",
        "m_star": m_star,
        "m_star_cost": str(costs[m_star]),
        "flagship_cost": str(flagship_cost),
        "co_rate": str(co_rate),
        "fail_rate": str(fail_rate),
        "avg_cost": str(avg_cost),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
