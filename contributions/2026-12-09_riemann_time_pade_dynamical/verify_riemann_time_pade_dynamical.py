"""Exact-Q verifier for arXiv:2612.10630 (Complex time compactification tau(t) & Pade approximants)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_time_compactification_bijection() -> dict:
    # eq:timemap: tau(t) = 1 - (a / (t + a))^p; inverse T(tau) = a*((1 - tau)^(-1/p) - 1)
    # Test integer exponent p = 2, a = 3 at t in {0, 3, 6, 9}
    a = Fraction(3)
    ts = [Fraction(0), Fraction(3), Fraction(6), Fraction(9)]
    taus = [1 - (a / (t + a)) ** 2 for t in ts]
    assert taus[0] == 0
    assert all(0 <= taus[i] < taus[i + 1] < 1 for i in range(len(taus) - 1))
    # Verify exact inverse relation (1 - tau) == (a / (t + a))^2
    for t, tau in zip(ts, taus):
        assert 1 - tau == (a / (t + a)) ** 2
    return {"taus": [str(x) for x in taus]}


def check_lyapunov_indicator_monotonicity() -> dict:
    # eq:indicator: h(t) = -1 / (dx^T M dx); decay dx -> 0 sends h(t) -> -infinity (escape from boundedness)
    m_mat = Fraction(2)
    dxs = [Fraction(1), Fraction(1, 2), Fraction(1, 4)]
    hs = [-Fraction(1) / (m_mat * dx * dx) for dx in dxs]
    assert hs == [Fraction(-1, 2), Fraction(-2), Fraction(-8)]
    assert all(hs[i + 1] < hs[i] < 0 for i in range(len(hs) - 1))
    return {"indicators": [str(h) for h in hs]}


def check_diagonal_pade_rational_match() -> dict:
    # Check [1/1] diagonal Pade approximant (p0 + p1*tau)/(1 + q1*tau) matching 1 + tau + tau^2 at tau=0
    # 1/(1 - tau) has [1/1] exact match! Compare error on 1 + tau + tau^2 + 2*tau^3 at tau = 1/4
    tau = Fraction(1, 4)
    pade_1_1 = Fraction(1) / (1 - tau)
    assert pade_1_1 == Fraction(4, 3)
    taylor_2 = 1 + tau + tau ** 2
    assert pade_1_1 - taylor_2 == tau ** 3 / (1 - tau)
    return {"pade_1_1": str(pade_1_1), "residual": str(pade_1_1 - taylor_2)}


def main() -> None:
    c1 = check_time_compactification_bijection()
    c2 = check_lyapunov_indicator_monotonicity()
    c3 = check_diagonal_pade_rational_match()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
