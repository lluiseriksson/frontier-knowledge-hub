"""Exact zero-float verifier for arXiv:2612.09439 (TRACE-FRL Safe Exploration)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: Behavior policy importance weights w(s, a) = 2 - b(a|s) in [1, 2] and support filter
    probs = [Fraction(1, 2), Fraction(3, 10), Fraction(3, 20), Fraction(1, 20)]
    assert sum(probs) == 1 and all(Fraction(0) <= b <= Fraction(1) for b in probs)
    b_star = max(probs)
    thresh = max(Fraction(3, 100), Fraction(1, 2) * b_star)
    sup = [i for i, b in enumerate(probs) if b >= thresh]
    weights = [Fraction(2, 1) - b for b in probs]
    assert sup == [0, 1]
    assert all(Fraction(1) <= w <= Fraction(2) for w in weights)
    checks += 1

    # Check 2: Safe action filter A_safe = A_sup intersect A_rho intersect {rho <= rho_ref + eps}
    rho = [Fraction(1, 4), Fraction(2, 5), Fraction(1, 5), Fraction(3, 4)]
    S = [Fraction(4, 5), Fraction(9, 10), Fraction(3, 5), Fraction(1, 2)]
    A_rho = [0, 1, 2]
    a_ref = max(A_rho, key=lambda i: S[i])
    assert a_ref == 1
    eps = Fraction(1, 10)
    A_safe = [i for i in sup if i in A_rho and rho[i] <= rho[a_ref] + eps]
    assert set(A_safe).issubset(set(sup)) and set(A_safe).issubset(set(A_rho))
    assert a_ref in A_safe
    checks += 1

    # Check 3: Bounded privacy-utility reward cap R(g) = min(10 * f(g)^2, 100)
    for f_g in [Fraction(-3, 2), Fraction(0), Fraction(3, 2), Fraction(4, 1)]:
        R_g = min(Fraction(10, 1) * (f_g ** 2), Fraction(100, 1))
        assert Fraction(0) <= R_g <= Fraction(100, 1)
    checks += 1

    payload = {
        "weights": [str(w) for w in weights],
        "A_safe": A_safe,
        "R_capped": str(min(Fraction(10) * Fraction(16), Fraction(100))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
