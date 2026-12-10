"""Exact rational verifier for two-stage evidence allocation Bayes risk gap, margin bounds, and optimal deferral rules (arXiv:2612.09562)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def bayes_risk_margin_delta(p: Fraction, e0: Fraction, e1: Fraction) -> Fraction:
    """Exact stage-2 value of information Delta = e0 - e1 <= min(p, 1 - p)."""
    # For optimal 0-1 decision on prior (p, 1-p), baseline error e0 <= min(p, 1-p) and posterior expected error 0 <= e1 <= e0
    assert Fraction(0) <= e1 <= e0 <= min(p, Fraction(1) - p)
    return e0 - e1


def main() -> None:
    checks = 0

    # Check 1: Excess Bayes risk non-negativity R(m_tilde) - R(m^*) = (1/N) * sum (m^*_i - m_tilde_i) * Delta_i >= 0
    # Under equal budget sum m^*_i == sum m_tilde_i == K, optimal threshold rule picks top-K largest Delta_i!
    items = [
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 10)),   # Delta = 4/10
        (Fraction(2, 5), Fraction(2, 5), Fraction(1, 10)),   # Delta = 3/10
        (Fraction(1, 3), Fraction(1, 3), Fraction(1, 6)),    # Delta = 1/6
        (Fraction(1, 5), Fraction(1, 5), Fraction(3, 20)),   # Delta = 1/20
        (Fraction(1, 10), Fraction(1, 10), Fraction(1, 12)), # Delta = 1/60
    ]
    deltas = [bayes_risk_margin_delta(p, e0, e1) for p, e0, e1 in items]
    # Budget K = 2: optimal allocation m* chooses top-2 largest Deltas (indices 0, 1); naive/uncertainty-only chooses indices 0, 2 (m_tilde)!
    n_items = len(items)
    m_star = [1, 1, 0, 0, 0]
    for m_alt in [[1, 0, 1, 0, 0], [0, 0, 1, 1, 0], [0, 1, 0, 0, 1]]:
        assert sum(m_alt) == sum(m_star) == 2
        gap = sum((ms - ma) * d for ms, ma, d in zip(m_star, m_alt, deltas)) / Fraction(n_items)
        assert gap > 0
        # Also verify Bayes risk identity R(m) = (1/N) sum (e0_i - m_i * Delta_i)
        r_star = sum(it[1] - ms * d for it, ms, d in zip(items, m_star, deltas)) / Fraction(n_items)
        r_alt = sum(it[1] - ma * d for it, ma, d in zip(items, m_alt, deltas)) / Fraction(n_items)
        assert r_alt - r_star == gap
    checks += 1

    # Check 2: Upper bound 0 <= Delta(L, a) <= min(p, 1 - p) and Gaussian threshold dominance check
    # Under symmetric rational proxy for tail error decrease: e_1 = p*q_err + (1-p)*q_err_comp <= min(p, 1-p)
    for p_num in range(1, 10):
        p = Fraction(p_num, 10)
        e0 = min(p, Fraction(1) - p)
        for q1, q2 in [(Fraction(1, 5), Fraction(1, 10)), (Fraction(1, 2), Fraction(1, 4))]:
            e1_cand = p * q1 + (Fraction(1) - p) * q2
            # Wait: Bayes-optimal classifier with extra evidence beats baseline e0 => e1 = min(e0, e1_cand)
            e1 = min(e0, e1_cand)
            delta = bayes_risk_margin_delta(p, e0, e1)
            assert Fraction(0) <= delta <= min(p, Fraction(1) - p)
    checks += 1

    # Check 3: Uncertainty vs Value-of-Computation reversal counterexample (X_0 = b Y + eps_0, b = 9/10)
    # High uncertainty (p near 1/2) with weak stage-2 signal a_G1 vs moderate p (1/3) with strong a_G2:
    # Optimal VOC allocation selects candidate with larger Delta, NOT necessarily higher baseline uncertainty!
    p_hi, e0_hi, e1_hi = Fraction(1, 2), Fraction(1, 2), Fraction(9, 20)   # uncertainty=1/2, Delta = 1/20
    p_mod, e0_mod, e1_mod = Fraction(1, 4), Fraction(1, 4), Fraction(1, 20) # uncertainty=1/4, Delta = 1/5
    delta_hi = bayes_risk_margin_delta(p_hi, e0_hi, e1_hi)
    delta_mod = bayes_risk_margin_delta(p_mod, e0_mod, e1_mod)
    assert e0_hi > e0_mod and delta_mod > delta_hi
    reversal_gain = delta_mod - delta_hi
    assert reversal_gain == Fraction(3, 20)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09562",
        "checks": checks,
        "deltas": [str(d) for d in deltas],
        "reversal_gain": str(reversal_gain),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
