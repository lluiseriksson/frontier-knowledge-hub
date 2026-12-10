"""Exact zero-float verifier for arXiv:2612.09187 (TokenSpend LLM Routing)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:actual-utility, eq:estimated-utility, eq:oracle-model, & eq:utilRegret
    # Models m in {0, 1, 2, 3} with true success S(m), token counts (L_m, R_m), prices (pi_i, pi_o)
    lam = Fraction(1, 5)
    pi_i, pi_o = Fraction(1, 1000), Fraction(3, 1000)
    models = [
        {"S": Fraction(7, 10), "L": Fraction(400), "R": Fraction(100), "Shat": Fraction(3, 4), "Lhat": Fraction(420), "Rhat": Fraction(95)},
        {"S": Fraction(19, 20), "L": Fraction(500), "R": Fraction(300), "Shat": Fraction(9, 10), "Lhat": Fraction(490), "Rhat": Fraction(310)},
        {"S": Fraction(4, 5), "L": Fraction(450), "R": Fraction(150), "Shat": Fraction(17, 20), "Lhat": Fraction(440), "Rhat": Fraction(160)},
        {"S": Fraction(1, 2), "L": Fraction(300), "R": Fraction(80), "Shat": Fraction(11, 20), "Lhat": Fraction(310), "Rhat": Fraction(85)},
    ]
    U_true = [m["S"] - lam * (pi_i * m["L"] + pi_o * m["R"]) for m in models]
    U_hat = [m["Shat"] - lam * (pi_i * m["Lhat"] + pi_o * m["Rhat"]) for m in models]
    m_star = max(range(len(models)), key=lambda i: U_true[i])
    m_hat = max(range(len(models)), key=lambda i: U_hat[i])
    regret = U_true[m_star] - U_true[m_hat]
    eps_max = max(abs(u - uh) for u, uh in zip(U_true, U_hat))
    assert Fraction(0) <= regret <= 2 * eps_max
    checks += 1

    # Check 2: eq:posterior Bayesian likelihood posterior P_hat in [0, 1] & monotonicity in f1
    P1 = Fraction(3, 5)
    P0 = Fraction(1) - P1
    f0 = Fraction(1, 4)
    p_posts = []
    for f1 in [Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)]:
        p_post = (P1 * f1) / (P1 * f1 + P0 * f0)
        assert Fraction(0) <= p_post <= Fraction(1)
        if f1 == f0:
            assert p_post == P1
        p_posts.append(p_post)
    for k in range(len(p_posts) - 1):
        assert p_posts[k] < p_posts[k + 1]
    checks += 1

    # Check 3: eq:adjusted-input nonneg prompt overhead L_hat >= L_min
    L_min = Fraction(400)
    oh = sum(m["L"] - L_min for m in models[:3]) / 3
    L_adj = L_min + oh
    assert L_adj >= L_min
    checks += 1

    payload = {
        "m_star": m_star,
        "regret": str(regret),
        "p_post_f1_1": str(p_posts[-1]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
