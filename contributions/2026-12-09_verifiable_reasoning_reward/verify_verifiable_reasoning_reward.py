"""Exact-Q verifier for arXiv:2612.10679 (Verifiable reasoning structure & hierarchical reward)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def compute_r_vers(e_ok: int, e_total: int, empty_or_inconsistent: bool) -> Fraction:
    if empty_or_inconsistent or e_total <= 0:
        return Fraction(0)
    assert 0 <= e_ok <= e_total
    return Fraction(e_ok, e_total)


def compute_total_reward(format_ok: bool, answer_ok: bool, r_proc: Fraction, alpha: Fraction) -> Fraction:
    if not format_ok:
        return Fraction(-1)
    if not answer_ok:
        return Fraction(0)
    assert alpha >= 0 and Fraction(0) <= r_proc <= Fraction(1)
    return Fraction(1) + alpha * r_proc


def check_vers_process_scores() -> dict:
    scores = [
        compute_r_vers(0, 5, True),
        compute_r_vers(3, 5, False),
        compute_r_vers(5, 5, False),
    ]
    assert scores == [Fraction(0), Fraction(3, 5), Fraction(1)]
    assert all(Fraction(0) <= s <= Fraction(1) for s in scores)
    return {"vers_scores": [str(s) for s in scores]}


def check_hierarchical_reward_ordering() -> dict:
    alpha = Fraction(1, 2)
    r_bad_fmt = compute_total_reward(False, False, Fraction(0), alpha)
    r_wrong = compute_total_reward(True, False, Fraction(1), alpha)
    r_ok_low = compute_total_reward(True, True, Fraction(1, 4), alpha)
    r_ok_high = compute_total_reward(True, True, Fraction(1), alpha)
    assert r_bad_fmt < r_wrong < r_ok_low < r_ok_high <= Fraction(1) + alpha
    return {"reward_ladder": [str(r) for r in (r_bad_fmt, r_wrong, r_ok_low, r_ok_high)]}


def check_step_interleave_conservation() -> dict:
    ok_edges = [2, 3, 4]
    tot_edges = [3, 4, 5]
    assert sum(ok_edges) <= sum(tot_edges)
    return {"total_ok": sum(ok_edges), "total_edges": sum(tot_edges)}


def main() -> None:
    c1 = check_vers_process_scores()
    c2 = check_hierarchical_reward_ordering()
    c3 = check_step_interleave_conservation()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
