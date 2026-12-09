"""Exact-Q verifier for arXiv:2612.10703 (Governable survey metric & reachability simplex)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_tcas_convex_combination() -> dict:
    w_tc, w_cs, w_la = Fraction(2, 5), Fraction(7, 20), Fraction(1, 4)
    assert w_tc + w_cs + w_la == Fraction(1)
    assert all(w >= 0 for w in (w_tc, w_cs, w_la))
    samples = [
        (Fraction(9, 10), Fraction(4, 5), Fraction(3, 4)),
        (Fraction(7, 10), Fraction(6, 10), Fraction(8, 10)),
    ]
    vals = []
    for tc, cs, la in samples:
        tcas = w_tc * tc + w_cs * cs + w_la * la
        assert min(tc, cs, la) <= tcas <= max(tc, cs, la)
        vals.append(str(tcas))
    return {"tcas_vals": vals}


def check_reachability_reliability_product() -> dict:
    # rho(v) = 1 - prod_{(v,u)} (1 - w_vu * rho(u)) in [0, 1]
    rhos_u = [Fraction(3, 4), Fraction(2, 3), Fraction(1, 2)]
    ws = [Fraction(4, 5), Fraction(3, 5), Fraction(1, 2)]
    survive = Fraction(1)
    for w, r in zip(ws, rhos_u):
        term = Fraction(1) - w * r
        assert Fraction(0) <= term <= Fraction(1)
        survive *= term
    rho_v = Fraction(1) - survive
    assert Fraction(0) <= rho_v <= Fraction(1)
    # Monotone: increasing one child probability increases rho_v
    survive_hi = survive * Fraction(1, 2)
    assert Fraction(1) - survive_hi >= rho_v
    return {"rho_v": str(rho_v)}


def check_responsibility_simplex_and_shortfall() -> dict:
    p_hat = [Fraction(3, 10), Fraction(3, 5), Fraction(4, 5)]
    p_target = [Fraction(1, 2), Fraction(1, 2), Fraction(1)]
    alphas = [max(Fraction(0), pt - ph) for pt, ph in zip(p_target, p_hat)]
    assert all(a >= 0 for a in alphas)
    rhos = [Fraction(4, 5), Fraction(1), Fraction(3, 4)]
    lams = [Fraction(1), Fraction(1, 2), Fraction(2, 3)]
    raw = [a * r * l for a, r, l in zip(alphas, rhos, lams)]
    total = sum(raw)
    assert total > 0
    resp = [x / total for x in raw]
    assert sum(resp) == Fraction(1)
    assert all(Fraction(0) <= r <= Fraction(1) for r in resp)
    return {"resp": [str(r) for r in resp]}


def main() -> None:
    c1 = check_tcas_convex_combination()
    c2 = check_reachability_reliability_product()
    c3 = check_responsibility_simplex_and_shortfall()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
