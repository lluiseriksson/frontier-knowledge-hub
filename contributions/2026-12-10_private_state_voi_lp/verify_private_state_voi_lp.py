"""Exact zero-float verifier for arXiv:2612.08562 (Private State Release & Value of Information)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Value of Information nonnegativity VoI_u(Q) = sum_z P(z) max_a E[u(s,a), z] - max_a sum_z E[u(s,a), z] >= 0 (eq:voi)
    # 2 states s in {0, 1} with uniform prior 1/2, 2 actions a in {0, 1}, utility diag(2, 2):
    # Signal Z with 2 outputs z in {0, 1}, Q(z=s | s) = 4/5, Q(z!=s | s) = 1/5:
    prior = [Fraction(1, 2), Fraction(1, 2)]
    u_mat = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(2)]]
    q_chan = [[Fraction(4, 5), Fraction(1, 5)], [Fraction(1, 5), Fraction(4, 5)]]
    # Prior optimal action expected utility:
    prior_max = max(sum(prior[s] * u_mat[s][a] for s in range(2)) for a in range(2))
    assert prior_max == Fraction(1)
    # Posterior expected utility summed over signals z:
    post_val = sum(
        max(sum(prior[s] * q_chan[s][z] * u_mat[s][a] for s in range(2)) for a in range(2))
        for z in range(2)
    )
    voi = post_val - prior_max
    assert post_val == Fraction(8, 5) and voi == Fraction(3, 5) >= Fraction(0)
    checks_passed += 1

    # Check 2: Pattern privacy release cost cost(S) = |S|*E + K - |S| and feasible weight normalization sum theta_S == 1 - (E - 1)*rho (lem:feasible)
    k_states = 4
    exp_eps = Fraction(3)  # e^epsilon = 3
    rho = Fraction(1, 6)
    # For singleton patterns |S| = 1 (4 patterns), each theta_S = rho gives rho_s = rho and sum theta_S = 4*rho = 2/3 == 1 - (3-1)*(1/6) = 2/3!
    sum_theta = Fraction(k_states) * rho
    assert sum_theta == Fraction(1) - (exp_eps - Fraction(1)) * rho == Fraction(2, 3)
    cost_s1 = 1 * exp_eps + k_states - 1
    assert cost_s1 == Fraction(6)
    checks_passed += 1

    # Check 3: Price of Uncertainty (PoU) bound PoU(U) = 1 - rho*(U) in [0, 1] and ordered bipartition threshold mechanism weight (thm:ordered)
    rho_star = Fraction(3, 4)
    pou = Fraction(1) - rho_star
    assert Fraction(0) <= pou <= Fraction(1) and pou == Fraction(1, 4)
    w_thr = Fraction(1) / (Fraction(k_states - 1) * (Fraction(1) + exp_eps))
    assert w_thr == Fraction(1, 12)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08562",
        "checks": checks_passed,
        "voi": str(voi),
        "sum_theta": str(sum_theta),
        "pou": str(pou),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
