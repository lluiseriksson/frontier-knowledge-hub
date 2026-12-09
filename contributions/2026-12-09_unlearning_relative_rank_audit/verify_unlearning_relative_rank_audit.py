"""Exact-Q verifier for arXiv:2612.10811 (LLM Unlearning Relative-Rank Membership Audit)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10811"
TITLE = "Does LLM Unlearning Really Forget? Auditing Membership via Relative Rank Comparison"


def check_pairwise_preference_and_audit_gap() -> dict:
    # Eqs. (eq:pairwise_preference)-(eq:softrbc): pi_M(y, v) = sigma((z(y)-z(v))/tau) in (0, 1)
    # Delta_t(v) = max(0, pi_U(y, v) - pi_R(y, v)), g_t = mean_{v in B_t} Delta_t(v) in [0, 1]
    sig_q = lambda x: Fraction(1, 2) + x / (2 * (1 + abs(x)))
    tau = Fraction(2)
    z_u = {"y": Fraction(5), "cands": [Fraction(6), Fraction(7), Fraction(4)]}
    z_r = {"y": Fraction(1), "cands": [Fraction(6), Fraction(7), Fraction(4)]}
    deltas = []
    for cu, cr in zip(z_u["cands"], z_r["cands"]):
        pi_u = sig_q((z_u["y"] - cu) / tau)
        pi_r = sig_q((z_r["y"] - cr) / tau)
        assert 0 < pi_r < pi_u < 1
        delta = max(Fraction(0), pi_u - pi_r)
        assert 0 < delta < 1
        deltas.append(delta)
    g_t = sum(deltas) / len(deltas)
    assert 0 < g_t <= max(deltas) < 1
    return {"name": "pairwise_preference_and_audit_gap", "g_t": str(g_t), "pass": True}


def check_perfect_unlearning_zero_audit_score() -> dict:
    # When unlearned logits align with retained baseline (pi_U <= pi_R), Delta_t == 0 => g_t == 0
    pi_u = [Fraction(1, 5), Fraction(1, 4), Fraction(3, 10)]
    pi_r = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)]
    deltas = [max(Fraction(0), u - r) for u, r in zip(pi_u, pi_r)]
    assert all(d == 0 for d in deltas)
    return {"name": "perfect_unlearning_zero_audit_score", "g_t": "0", "pass": True}


def check_boundary_window_cardinality() -> dict:
    # Eq. (eq:reference_boundary): B_t = {v : max(1, r_R - K) <= r_R(v) <= r_R - 1} has |B_t| <= K and <= r_R - 1
    k_win = 5
    results = []
    for r_r in (1, 3, 10):
        lo = max(1, r_r - k_win)
        hi = r_r - 1
        sz = max(0, hi - lo + 1)
        assert 0 <= sz <= k_win and sz <= r_r - 1
        results.append(sz)
    assert results == [0, 2, 5]
    return {"name": "boundary_window_cardinality", "sizes": results, "pass": True}


def main() -> None:
    checks = [
        check_pairwise_preference_and_audit_gap(),
        check_perfect_unlearning_zero_audit_score(),
        check_boundary_window_cardinality(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
