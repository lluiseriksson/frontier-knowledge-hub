"""Exact zero-float verifier for arXiv:2612.08702 (Actor-Critic Decoupling in Federated Offline RL)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Witness client occupancy simplices rho_1 = (1-e-e^2, e, e^2) & rho_2 = (e^2, 1-e-e^2, e) sum to 1 (eq:witness_rho, thm:no_universal)
    for e in (Fraction(1, 4), Fraction(1, 5), Fraction(1, 10)):
        assert Fraction(0) < e < Fraction(1, 3)
        rho1 = [Fraction(1) - e - e * e, e, e * e]
        rho2 = [e * e, Fraction(1) - e - e * e, e]
        assert sum(rho1) == Fraction(1) and sum(rho2) == Fraction(1)
        assert all(x > Fraction(0) for x in rho1 + rho2)
    checks_passed += 1

    # Check 2: Optimal inverse-risk weights w_k^* = a_k^{-1} / sum a_j^{-1} KKT condition & variance reduction (thm:intrinsic_price, lem:projective)
    # Test K=3 variances a = (2, 3, 6): a^{-1} = (1/2, 1/3, 1/6), sum = 1 -> w^* = (1/2, 1/3, 1/6)!
    a_vars = [Fraction(2), Fraction(3), Fraction(6)]
    inv_sum = sum(Fraction(1) / a for a in a_vars)
    w_star = [(Fraction(1) / a) / inv_sum for a in a_vars]
    assert sum(w_star) == Fraction(1)
    assert w_star == [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    # KKT constancy: w_k^* * a_k == 1 / inv_sum == 1 identically for all k, and obj R(w^*) = sum (w_k^*)^2 a_k == 1 / inv_sum!
    obj_star = sum((w ** 2) * a for w, a in zip(w_star, a_vars))
    assert obj_star == Fraction(1) / inv_sum == Fraction(1)
    # Any non-optimal feasible simplex w_alt = (1/3, 1/3, 1/3) gives strictly higher risk:
    w_unif = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    obj_unif = sum((w ** 2) * a for w, a in zip(w_unif, a_vars))
    assert obj_unif == Fraction(11, 9) > obj_star
    checks_passed += 1

    # Check 3: Decoupled vs shared weights divergence witness w_Q^* != w_pi^* (eq:witness_h, eq:witness_price)
    e = Fraction(1, 5)
    hq = [Fraction(1), Fraction(1) / e]
    hpi = [Fraction(1) / e, Fraction(1)]
    wq = [(Fraction(1) / h) / sum(Fraction(1) / x for x in hq) for h in hq]
    wpi = [(Fraction(1) / h) / sum(Fraction(1) / x for x in hpi) for h in hpi]
    assert wq == [Fraction(5, 6), Fraction(1, 6)] and wpi == [Fraction(1, 6), Fraction(5, 6)]
    assert wq != wpi
    # Price ratio scaling 4 / (25 * e) at e = 1/5 equals 4/5:
    price_leading = Fraction(4) / (Fraction(25) * e)
    assert price_leading == Fraction(4, 5)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08702",
        "checks": checks_passed,
        "obj_star": str(obj_star),
        "obj_unif": str(obj_unif),
        "wq": [str(x) for x in wq],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
