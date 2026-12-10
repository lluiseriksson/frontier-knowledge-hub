"""Exact zero-float verifier for arXiv:2612.09006 (MorphFlow Dynamic Topology)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Zero-sum advantage centering in dueling Q-network: mean_a Q(z, a) == V(z) (eq:dueling)
    v_val = Fraction(7, 3)
    raw_advs = [Fraction(2), Fraction(-1, 2), Fraction(5, 4), Fraction(1, 4)]
    mean_adv = sum(raw_advs, Fraction(0)) / Fraction(len(raw_advs))
    q_vals = [v_val + a - mean_adv for a in raw_advs]
    centered_sum = sum(a - mean_adv for a in raw_advs)
    assert centered_sum == Fraction(0)
    assert sum(q_vals, Fraction(0)) / Fraction(len(q_vals)) == v_val
    # Best action preserves argmax ordering of A_theta:
    assert q_vals.index(max(q_vals)) == raw_advs.index(max(raw_advs))
    checks_passed += 1

    # Check 2: Densified return monotonicity & terminal reward penalty separation (eq:terminal-reward, eq:densified-reward)
    kappa = Fraction(4, 5)
    t_term = 5
    r_term = Fraction(3, 2)
    r_dense = [Fraction(0) + (kappa ** (t_term - t)) * r_term for t in range(t_term)] + [r_term]
    for t in range(t_term):
        assert Fraction(0) < r_dense[t] < r_dense[t + 1] <= r_term
        assert r_dense[t + 1] == r_dense[t] / kappa if False else r_dense[t] == kappa * r_dense[t + 1]
    checks_passed += 1

    # Check 3: Epsilon-Boltzmann population distribution sum p(G) == 1 & min exploration floor >= rho/|P| (eq:pop-sample)
    rho = Fraction(1, 10)
    boltz_num = [Fraction(1), Fraction(3), Fraction(6)]
    z_boltz = sum(boltz_num, Fraction(0))
    n_pop = len(boltz_num)
    probs = [(Fraction(1) - rho) * (w / z_boltz) + rho / Fraction(n_pop) for w in boltz_num]
    assert sum(probs, Fraction(0)) == Fraction(1)
    for p in probs:
        assert p >= rho / Fraction(n_pop)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09006",
        "checks": checks_passed,
        "q_max": str(max(q_vals)),
        "probs_sum": str(sum(probs, Fraction(0))),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
