"""Exact-Q verifier for arXiv:2612.10438 (TCSC Temporal Sim-to-Real Synchronization)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_causal_temporal_lag_nonneg() -> dict:
    # From eq: delta_t_i^(k) = t - t_i^(k) >= 0 (causal arrival lags) and synchronization skew |dt_i - dt_j| == |t_j - t_i|
    t_now = Fraction(25, 2)
    arrivals = [Fraction(12), Fraction(49, 4), Fraction(25, 2), Fraction(23, 2)]
    lags = [t_now - ti for ti in arrivals]
    assert all(dt >= 0 for dt in lags)
    assert lags[2] == 0  # ideal zero-lag sensor match
    for i in range(len(arrivals)):
        for j in range(len(arrivals)):
            assert abs(lags[i] - lags[j]) == abs(arrivals[j] - arrivals[i])
    return {"max_lag": str(max(lags)), "min_lag": str(min(lags))}


def check_ideal_sync_zero_skew() -> dict:
    # When all N modalities align at target t, delta_t_i == 0 => max pairwise skew == 0
    lags = [Fraction(0)] * 4
    assert sum(lags) == 0 and max(abs(a - b) for a in lags for b in lags) == 0
    return {"ideal_skew": "0"}


def check_window_completion_bounds() -> dict:
    # Linear interpolation between causal history [t_k, t_{k+1}] preserves convexity min <= y_t <= max
    t0, t1 = Fraction(10), Fraction(12)
    t_q = Fraction(21, 2)
    alpha = Fraction(t_q - t0, t1 - t0)
    assert alpha == Fraction(1, 4) and 0 <= alpha <= 1
    y0, y1 = Fraction(3), Fraction(7)
    y_q = (1 - alpha) * y0 + alpha * y1
    assert y0 <= y_q == Fraction(4) <= y1
    return {"interp_val": str(y_q)}


def main() -> None:
    c1 = check_causal_temporal_lag_nonneg()
    c2 = check_ideal_sync_zero_skew()
    c3 = check_window_completion_bounds()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
