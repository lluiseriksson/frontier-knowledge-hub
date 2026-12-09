"""Exact-Q verifier for arXiv:2612.10395 (AutoResearch Arena Monotone Trace & Clipped Normalization)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_running_best_monotonicity() -> dict:
    # From eq:direction_best: B_i = max_{0 <= j <= i} v_j satisfies non-decreasing trace B_0 <= B_1 <= ... <= B_{N-1}
    scores = [Fraction(2), Fraction(-1), Fraction(7, 2), Fraction(3), Fraction(5)]
    sign = 1
    v = [sign * y for y in scores]
    B = []
    cur = v[0]
    for vi in v:
        cur = max(cur, vi)
        B.append(cur)
    assert B == [Fraction(2), Fraction(2), Fraction(7, 2), Fraction(7, 2), Fraction(5)]
    assert all(B[i] <= B[i + 1] for i in range(len(B) - 1))
    return {"B_last": str(B[-1])}


def check_clipped_score_normalization() -> dict:
    # From eq:normalization: g_t(y) = clip_{[0, 1]}((h(y) - h_poor)/(h_good - h_poor)) in [0, 1]
    # with g_t(y_poor) == 0, g_t(y_good) == 1, and monotone preservation!
    h_poor, h_good = Fraction(20), Fraction(80)
    vals = [Fraction(10), Fraction(20), Fraction(50), Fraction(80), Fraction(95)]
    gs = [max(Fraction(0), min(Fraction(1), Fraction(y - h_poor, h_good - h_poor))) for y in vals]
    assert gs == [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1), Fraction(1)]
    assert all(Fraction(0) <= g <= 1 for g in gs)
    return {"g_mid": str(gs[2])}


def check_validity_rate_range() -> dict:
    # A_f = valid_count / (|T| * |M|) strictly in [0, 1] and 1 - A_f == invalid_rate
    total = 12
    valid = 9
    A_f = Fraction(valid, total)
    invalid = Fraction(total - valid, total)
    assert Fraction(0) <= A_f == Fraction(3, 4) <= 1 and A_f + invalid == 1
    return {"A_f": str(A_f)}


def main() -> None:
    c1 = check_running_best_monotonicity()
    c2 = check_clipped_score_normalization()
    c3 = check_validity_rate_range()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
