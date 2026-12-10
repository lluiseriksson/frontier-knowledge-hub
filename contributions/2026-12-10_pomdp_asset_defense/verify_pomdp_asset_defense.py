"""Exact zero-float verifier for arXiv:2612.08570 (POMDP Asset Defense World Model)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Exact discrete POMDP Bayes filter update b_{t+1}(x') propto P_O(o | x') sum_x P_X(x' | x, a) b_t(x)
    # 2 latent attack states {0: clear, 1: active}, exact rational transition and observation likelihoods:
    b0 = [Fraction(3, 4), Fraction(1, 4)]
    assert sum(b0) == Fraction(1)
    p_trans = [
        [Fraction(4, 5), Fraction(1, 5)],  # from state 0 to {0, 1}
        [Fraction(1, 5), Fraction(4, 5)],  # from state 1 to {0, 1}
    ]
    # Predict b_pred[x'] = sum_x p_trans[x][x'] * b0[x]:
    b_pred = [sum(p_trans[x][xp] * b0[x] for x in range(2)) for xp in range(2)]
    assert b_pred == [Fraction(13, 20), Fraction(7, 20)] and sum(b_pred) == Fraction(1)
    # Observe o = 1 (radar alert) with P_O(o=1 | x'=0) = 1/10, P_O(o=1 | x'=1) = 4/5:
    obs_lik = [Fraction(1, 10), Fraction(4, 5)]
    unnorm = [obs_lik[xp] * b_pred[xp] for xp in range(2)]
    z_norm = sum(unnorm)
    b1 = [u / z_norm for u in unnorm]
    assert z_norm == Fraction(69, 200)
    assert b1 == [Fraction(13, 69), Fraction(56, 69)] and sum(b1) == Fraction(1)
    checks_passed += 1

    # Check 2: Asset defense expected return objective J = -(sum_leaks V(impact) + c_launch * N_launch)
    asset_vals = [Fraction(10), Fraction(25)]
    leak_probs = [Fraction(1, 5), Fraction(2, 5)]  # expected leak loss = 2 + 10 = 12
    c_launch = Fraction(3)
    n_launch = 2
    j_obj = -(sum(v * p for v, p in zip(asset_vals, leak_probs)) + c_launch * Fraction(n_launch))
    assert j_obj == Fraction(-18) < Fraction(0)
    checks_passed += 1

    # Check 3: Posterior update total variation / Bayes information consistency P(x'=1 | o=1) > P(x'=1)
    assert b1[1] == Fraction(56, 69) > b_pred[1] == Fraction(7, 20)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08570",
        "checks": checks_passed,
        "z_norm": str(z_norm),
        "b1": [str(x) for x in b1],
        "j_obj": str(j_obj),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
