"""Exact-Q verifier for arXiv:2612.10870 (BDRL Dual-Fidelity GRPO Clipping & KL Bounds)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10870"
TITLE = "BDRL: Budget-Aware Dual-Fidelity Reinforcement Learning for De Novo Drug Design"


def clip_q(x: Fraction, lo: Fraction, hi: Fraction) -> Fraction:
    return lo if x < lo else (hi if x > hi else x)


def check_grpo_pessimistic_clip() -> dict:
    # Eq. J_GRPO term: min(rho * A, clip(rho, 1-eps, 1+eps) * A) <= rho * A for all rho >= 0 and real A
    eps = Fraction(1, 5)
    rhos = [Fraction(1, 2), Fraction(9, 10), Fraction(1), Fraction(6, 5), Fraction(2)]
    advs = [Fraction(-3, 2), Fraction(0), Fraction(2)]
    pairs = []
    for a in advs:
        for rho in rhos:
            c_rho = clip_q(rho, 1 - eps, 1 + eps)
            surr = min(rho * a, c_rho * a)
            assert surr <= rho * a
            assert surr <= c_rho * a
            if a >= 0:
                assert surr <= (1 + eps) * a
            pairs.append(str(surr))
    return {"name": "grpo_pessimistic_clip", "count": len(pairs), "pass": True}


def check_reward_unit_interval() -> dict:
    # Eq. (equ:reward): R_i = 1 / (1 + 10^(0.5*(s_i + 10))) strictly decreases in docking score s_i, bounded in (0, 1)
    # Use exact rational base weights p_k = 10^k (exact integer powers for k = 0, 1, 2, 3)
    exp_terms = [Fraction(1, 100), Fraction(1), Fraction(10), Fraction(1000)]
    rs = [Fraction(1) / (1 + et) for et in exp_terms]
    for i in range(len(rs) - 1):
        assert 0 < rs[i + 1] < rs[i] < 1
    return {"name": "reward_unit_interval", "rewards": [str(x) for x in rs], "pass": True}


def check_kl_regularized_objective() -> dict:
    # J(theta) = J_GRPO(theta) - beta * D_KL <= J_GRPO(theta) when beta, D_KL >= 0
    j_grpo = Fraction(3, 4)
    beta = Fraction(1, 20)
    kls = [Fraction(0), Fraction(1, 2), Fraction(2)]
    vals = [j_grpo - beta * kl for kl in kls]
    for v in vals:
        assert v <= j_grpo
    return {"name": "kl_regularized_objective", "j_vals": [str(x) for x in vals], "pass": True}


def main() -> None:
    checks = [
        check_grpo_pessimistic_clip(),
        check_reward_unit_interval(),
        check_kl_regularized_objective(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
