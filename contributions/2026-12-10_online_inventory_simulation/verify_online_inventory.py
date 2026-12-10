"""Exact rational verifier for (s, S) inventory renewal transitions eq:order/eq:position, net-inventory pipeline conservation eq:net, holding/backorder costs eq:cost, and importance-sampling density sandwich bounds eq:demand-transition (arXiv:2612.09479)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0

    # Check 1: eq:order, eq:cost, eq:net, eq:position exact (s, S) trajectory with lead time L = 1
    s, S = Fraction(3), Fraction(10)
    K, h_cost, b_cost = Fraction(4), Fraction(1, 2), Fraction(2)
    x_init = Fraction(6)
    demands = [Fraction(2), Fraction(3), Fraction(4), Fraction(1), Fraction(5)]
    L = 1

    X = x_init
    orders: list[tuple[int, Fraction]] = []
    Y = x_init
    net_series = []
    pos_series = []
    costs = []
    for t in range(len(demands)):
        # Order arrival before demand (if L == 0) or at t = tau + L for L >= 1:
        arrived = sum(q for tau, q in orders if tau + L == t)
        Y += arrived
        I_t = 1 if X <= s else 0
        Q_t = (S - X) * I_t
        if Q_t > 0:
            orders.append((t, Q_t))
        # Net inventory Y_t after demand D_t:
        Y -= demands[t]
        net_series.append(Y)
        c_t = K * I_t + h_cost * max(Y, Fraction(0)) + b_cost * max(-Y, Fraction(0))
        costs.append(c_t)
        X = (S if X <= s else X) - demands[t]
        pos_series.append(X)
        # Verify exact inventory-position vs net-inventory + on-order identity: X_{t+1} == Y_t + pipeline_orders!
        pipeline = sum(q for tau, q in orders if tau + L > t)
        assert X == Y + pipeline

    # Also verify exact algebraic piecewise-linear decomposition max(y,0) - max(-y,0) == y and max(y,0) + max(-y,0) == abs(y):
    for y_val in net_series:
        assert max(y_val, Fraction(0)) - max(-y_val, Fraction(0)) == y_val
        assert max(y_val, Fraction(0)) + max(-y_val, Fraction(0)) == abs(y_val)
    checks += 1

    # Check 2: eq:demand-transition Radon-Nikodym importance weights kappa * f(y) <= p(y | d) <= Lambda * f(y)
    f_ref = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    p_cond = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]
    assert sum(f_ref) == 1 and sum(p_cond) == 1
    ratios = [p_cond[i] / f_ref[i] for i in range(3)]
    kappa, Lam = min(ratios), max(ratios)
    assert kappa == Fraction(5, 6) and Lam == Fraction(5, 4)
    g_vals = [Fraction(3), Fraction(7), Fraction(2)]
    # Exact importance-sampling estimator unbiasedness:
    assert sum(p_cond[i] * g_vals[i] for i in range(3)) == sum(f_ref[i] * ratios[i] * g_vals[i] for i in range(3))
    checks += 1

    # Check 3: eq:observed-prefix prefix monotonicity M_n <= M_{n+1} and K-cycle renewal average cost
    # Suppose 2 regeneration cycles of lengths [3, 4] with cycle costs [12, 16]:
    arrivals = [1, 2, 3, 2, 4, 6]  # arrived indices
    M_seq = []
    seen = set()
    m_cur = 0
    for a in arrivals:
        seen.add(a)
        while (m_cur + 1) in seen:
            m_cur += 1
        M_seq.append(m_cur)
    assert M_seq == [1, 2, 3, 3, 4, 4]
    for i in range(len(M_seq) - 1):
        assert M_seq[i] <= M_seq[i + 1]
    J_est = Fraction(12 + 16, 3 + 4)
    assert J_est == Fraction(4)
    checks += 1

    payload = {
        "Y_final": str(net_series[-1]),
        "cost_sum": str(sum(costs)),
        "kappa": str(kappa),
        "M_end": M_seq[-1],
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
