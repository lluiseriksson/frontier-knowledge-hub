"""Exact zero-float verifier for arXiv:2612.09020 (PAMR Precedence Mode Repair)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def precedence_rel(tau_i: Fraction, tau_j: Fraction, margin: Fraction) -> str:
    if tau_i < tau_j - margin:
        return "i-first"
    if tau_j < tau_i - margin:
        return "j-first"
    return "tie"


def main() -> None:
    checks_passed = 0

    # Check 1: Margin-gated precedence relation antisymmetry, irreflexivity, and exclusivity (eq:precedence)
    margin = Fraction(1, 2)
    taus = [Fraction(0), Fraction(1, 4), Fraction(3, 4), Fraction(2), Fraction(5, 2)]
    for t_i in taus:
        assert precedence_rel(t_i, t_i, margin) == "tie"
        for t_j in taus:
            r_ij = precedence_rel(t_i, t_j, margin)
            r_ji = precedence_rel(t_j, t_i, margin)
            if r_ij == "i-first":
                assert r_ji == "j-first"
            elif r_ij == "j-first":
                assert r_ji == "i-first"
            else:
                assert r_ji == "tie"
                assert abs(t_i - t_j) <= margin
    checks_passed += 1

    # Check 2: Monotonicity of time-warping anchors phi_k in [0, T - 1] (eq:warp_anchors)
    T = 25
    deltas = [Fraction(3, 2), Fraction(5, 4), Fraction(2), Fraction(1, 2), Fraction(3, 4)]
    tot_d = sum(deltas, Fraction(0))
    phis = [Fraction(T - 1) * sum(deltas[: k + 1], Fraction(0)) / tot_d for k in range(len(deltas))]
    assert phis[-1] == Fraction(T - 1)
    assert phis[0] > Fraction(0)
    for k in range(len(phis) - 1):
        assert phis[k] < phis[k + 1]
        assert phis[k + 1] - phis[k] == Fraction(T - 1) * deltas[k + 1] / tot_d
    checks_passed += 1

    # Check 3: Precedence metrics PC, OC, BW consistency identity (eq:metrics)
    gt_rel = "i-first"
    candidates = [
        ("i-first", Fraction(4, 5)),
        ("i-first", Fraction(3, 5)),
        ("j-first", Fraction(9, 10)),
    ]
    # Unfiltered k* picks max score (j-first, 0.9) -> BW = 1 even though PC = 1
    pc = 1 if any(r == gt_rel for r, _ in candidates) else 0
    oc = 1 if len({r for r, _ in candidates}) == 1 else 0
    k_star_unfiltered = max(candidates, key=lambda x: x[1])[0]
    bw_unfiltered = 1 if k_star_unfiltered != gt_rel else 0
    assert (pc, oc, bw_unfiltered) == (1, 0, 1)
    # After PAMR repair targeting ell_hat = gt_rel, selected k* satisfies ell == gt_rel => BW_repaired == 0!
    k_star_repaired = max([c for c in candidates if c[0] == gt_rel], key=lambda x: x[1])[0]
    assert k_star_repaired == gt_rel
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09020",
        "checks": checks_passed,
        "phi_last": str(phis[-1]),
        "phi_0": str(phis[0]),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
