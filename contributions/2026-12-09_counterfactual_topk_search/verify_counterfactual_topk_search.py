"""Exact pure-stdlib zero-float verifier for arXiv:2612.10107 (Counterfactual Top-K Search)."""
from fractions import Fraction
import hashlib
import itertools
import json


def verify_counterfactual_topk(q_true: list[tuple[Fraction, Fraction]],
                               q_est: list[tuple[Fraction, Fraction]],
                               k_branch: int) -> dict:
    """Verify G_t = max Q_inf - Q_inf(a_t^0), uniform gap <= r, and simple regret <= 2Kr."""
    t_len = len(q_true)
    assert t_len == len(q_est) and 1 <= k_branch <= t_len

    # Tuple format: (max_a Q(s_t, a), Q(s_t, a_t^0))
    g_true = [mx - base for mx, base in q_true]
    g_est = [mx - base for mx, base in q_est]
    assert all(g >= 0 for g in g_true) and all(g >= 0 for g in g_est)

    # Probe uniform error radius r = max |g_est[t] - g_true[t]| (which <= 2*eps if each Q error <= eps)
    rad_g = max(abs(ge - gt) for ge, gt in zip(g_est, g_true))

    # Top-K optimal subset S^* vs Top-K estimated subset S_hat
    idx_star = sorted(range(t_len), key=lambda t: (-g_true[t], t))[:k_branch]
    idx_hat = sorted(range(t_len), key=lambda t: (-g_est[t], t))[:k_branch]

    val_star = sum((g_true[t] for t in idx_star), Fraction(0))
    val_hat = sum((g_true[t] for t in idx_hat), Fraction(0))
    regret = val_star - val_hat
    assert regret >= 0

    # Also verify idx_star maximizes sum_{t in S} G_t across ALL C(T, K) subsets!
    max_all = max(sum((g_true[t] for t in comb), Fraction(0))
                  for comb in itertools.combinations(range(t_len), k_branch))
    assert val_star == max_all
    # Simple regret bound from prop:regret: sum_{S*} G_t - sum_{S_hat} G_t <= 2 * K * r_G
    assert regret <= 2 * k_branch * rad_g
    return {
        "k_branch": k_branch,
        "val_star": str(val_star),
        "val_hat": str(val_hat),
        "regret": str(regret),
        "bound_2kr": str(2 * k_branch * rad_g),
    }


def main() -> None:
    r1 = verify_counterfactual_topk(
        [(Fraction(9, 10), Fraction(1, 2)), (Fraction(4, 5), Fraction(3, 5)),
         (Fraction(3, 4), Fraction(1, 4)), (Fraction(1, 2), Fraction(2, 5))],
        [(Fraction(8, 10), Fraction(1, 2)), (Fraction(17, 20), Fraction(11, 20)),
         (Fraction(3, 5), Fraction(3, 10)), (Fraction(11, 20), Fraction(2, 5))],
        2,
    )
    r2 = verify_counterfactual_topk(
        [(Fraction(1), Fraction(1, 4)), (Fraction(3, 5), Fraction(1, 2)), (Fraction(4, 5), Fraction(3, 10))],
        [(Fraction(9, 10), Fraction(3, 10)), (Fraction(7, 10), Fraction(2, 5)), (Fraction(7, 10), Fraction(3, 10))],
        2,
    )
    r3 = verify_counterfactual_topk(
        [(Fraction(7, 10), Fraction(1, 5)), (Fraction(1, 2), Fraction(1, 2)), (Fraction(9, 10), Fraction(1, 10))],
        [(Fraction(7, 10), Fraction(1, 5)), (Fraction(1, 2), Fraction(1, 2)), (Fraction(9, 10), Fraction(1, 10))],
        1,
    )
    assert Fraction(r3["regret"]) == Fraction(0)

    payload = json.dumps({"paper": "2612.10107", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
