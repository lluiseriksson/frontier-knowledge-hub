"""Exact-Q verifier for metric-space directional dependence D_n = sum (k_ij - k_ij^2 / n) and xi_n = 1 - N_n / D_n (arXiv:2612.11143)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def msdc_check(ball_counts: list[int], n_samp: int, resid_num: Fraction):
    assert n_samp > 0 and all(0 <= k <= n_samp for k in ball_counts)
    d_n = sum(Fraction(k) - Fraction(k * k, n_samp) for k in ball_counts)
    assert d_n > 0 and 4 * d_n <= len(ball_counts) * n_samp
    assert 0 <= resid_num <= d_n
    xi_hat = 1 - resid_num / d_n
    assert 0 <= xi_hat <= 1
    return {"d_n": str(d_n), "xi_hat": str(xi_hat), "s_n": str(d_n - resid_num)}


def main() -> None:
    cases = [
        ([1, 2, 3, 2], 4, Fraction(1, 2)),
        ([3, 3, 3, 3], 6, Fraction(0, 1)),
        ([1, 4, 2], 5, Fraction(2, 1)),
    ]
    out = [msdc_check(*c) for c in cases]
    assert out[1]["xi_hat"] == "1" and out[0]["d_n"] == "7/2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
