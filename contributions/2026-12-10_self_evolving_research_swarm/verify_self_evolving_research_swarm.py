"""Exact zero-float verifier for arXiv:2612.08441 (Self-Evolving Swarm of AI Researchers)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Session cost & budget availability balance (eq:session_cost_v3, eq:pot_accumulation_v3)
    c_tr = Fraction(3, 10)
    c_ev = Fraction(7, 10)
    beta_i = Fraction(10)
    commitments = [Fraction(2), Fraction(3, 2), Fraction(5, 2)]  # sum = 6
    avail = beta_i - sum(commitments)
    assert avail == Fraction(4)
    n_tr, n_ev = 5, 3
    c_q = n_tr * c_tr + n_ev * c_ev
    assert c_q == Fraction(3, 2) + Fraction(21, 10) == Fraction(18, 5)
    # Trial step increases potential P^+ = P^- + c_tr
    p_minus = Fraction(11, 5)
    p_plus_tr = p_minus + c_tr
    p_plus_ev = p_minus + c_ev
    assert p_plus_tr == Fraction(5, 2) and p_plus_ev == Fraction(29, 10)
    assert p_plus_tr < p_plus_ev
    checks_passed += 1

    # Check 2: Discounted inheritance weights & exact reward conservation (eq:inheritance_reward_v3)
    lam_inh = Fraction(1, 2)
    distances = [0, 1, 1, 2, 3]  # ancestors within L_max = 3
    raw_w = [lam_inh ** d for d in distances]
    denom = sum(raw_w)  # 1 + 1/2 + 1/2 + 1/4 + 1/8 = 19/8
    alphas = [w / denom for w in raw_w]
    assert sum(alphas) == Fraction(1)
    d_q = Fraction(38)
    inherited = [d_q * a for a in alphas]
    assert inherited == [Fraction(16), Fraction(8), Fraction(8), Fraction(4), Fraction(2)]
    assert sum(inherited) == d_q
    checks_passed += 1

    # Check 3: Improvement gate & stopping predicate (eq:improve_v3, eq:optimization_loop)
    eps_p = Fraction(1, 10)
    m_x0 = Fraction(2)
    m_vals = [Fraction(2), Fraction(9, 4), Fraction(5, 2)]
    sigma_p = 1
    delta_star = max(sigma_p * (mv - m_x0) for mv in m_vals)
    assert delta_star == Fraction(1, 2)
    improve_last = (sigma_p * (m_vals[-1] - m_vals[1])) > eps_p  # 1/4 > 1/10
    stop_flag = (delta_star >= Fraction(1, 2)) or (len(m_vals) >= 10)
    assert improve_last is True and stop_flag is True
    checks_passed += 1

    cert = {
        "arxiv": "2612.08441",
        "avail": str(avail),
        "c_q": str(c_q),
        "inherited": [str(x) for x in inherited],
        "delta_star": str(delta_star),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
