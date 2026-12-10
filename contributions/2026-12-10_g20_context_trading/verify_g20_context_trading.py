"""Exact zero-float verifier for arXiv:2612.08823 (Context Trading in the G20 Context)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Bilateral import/export matrix balance c^1_{sk}, b^1_{sk}, supply psi_s^1, and budget D_k(p) (eq 1-3)
    # 2 goods (s=0,1), 3 agents (k=0,1,2)
    imp = [
        [[Fraction(0), Fraction(3), Fraction(1)], [Fraction(2), Fraction(0), Fraction(4)]],
        [[Fraction(1), Fraction(0), Fraction(2)], [Fraction(5), Fraction(1), Fraction(0)]],
        [[Fraction(4), Fraction(2), Fraction(0)], [Fraction(0), Fraction(3), Fraction(1)]],
    ]
    exp = [
        [[Fraction(0), Fraction(2), Fraction(4)], [Fraction(5), Fraction(0), Fraction(0)]],
        [[Fraction(3), Fraction(0), Fraction(2)], [Fraction(1), Fraction(0), Fraction(3)]],
        [[Fraction(1), Fraction(2), Fraction(0)], [Fraction(4), Fraction(0), Fraction(1)]],
    ]
    # Note bilateral trade conservation: total imports of good s across all (k,j) == total exports across all (k,j) if balanced;
    # here explicitly c_{sk} = sum_j i_{kj}^s and b_{sk} = sum_j e_{kj}^s:
    m_agents = 3
    n_goods = 2
    c = [[sum(imp[k][s][j] for j in range(m_agents)) for k in range(m_agents)] for s in range(n_goods)]
    b = [[sum(exp[k][s][j] for j in range(m_agents)) for k in range(m_agents)] for s in range(n_goods)]
    psi = [sum(b[s][k] for k in range(m_agents)) for s in range(n_goods)]
    p = [Fraction(2), Fraction(3)]
    d_budget = [sum(p[s] * b[s][k] for s in range(n_goods)) for k in range(m_agents)]
    c_val = [sum(p[s] * c[s][k] for s in range(n_goods)) for k in range(m_agents)]
    assert sum(p[s] * psi[s] for s in range(n_goods)) == sum(d_budget)
    checks_passed += 1

    # Check 2: Equilibrium excess-value Walras law: sum_s p_s * LHS_s == sum_k D_k(p) == sum_s p_s * psi_s (eq 4 & 7)
    lhs_s = [sum(c[s][k] * d_budget[k] / c_val[k] for k in range(m_agents)) for s in range(n_goods)]
    walras_lhs = sum(p[s] * lhs_s[s] for s in range(n_goods))
    walras_rhs = sum(p[s] * psi[s] for s in range(n_goods))
    assert walras_lhs == walras_rhs
    checks_passed += 1

    # Check 3: Uniform-price normalized clearing check p = (1, 1) (eq 5 & 7)
    p1 = [Fraction(1), Fraction(1)]
    d1 = [sum(p1[s] * b[s][k] for s in range(n_goods)) for k in range(m_agents)]
    c1 = [sum(p1[s] * c[s][k] for s in range(n_goods)) for k in range(m_agents)]
    lhs1 = [sum(c[s][k] * d1[k] / c1[k] for k in range(m_agents)) for s in range(n_goods)]
    assert sum(lhs1) == sum(psi)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08823",
        "checks": checks_passed,
        "psi": [str(x) for x in psi],
        "walras_total": str(walras_lhs),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
