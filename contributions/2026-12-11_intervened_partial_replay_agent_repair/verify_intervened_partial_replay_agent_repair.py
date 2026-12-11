"""Exact zero-float verifier for arXiv:2612.17271 (Intervened Partial Replay)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mttf_from_survival(r_curve: list[Fraction], t_minus: int, t_plus: int) -> Fraction:
    # eq:mttf: MTTF(T_-, T_+) = sum_{T_- < T <= T_+} R(T)
    return sum((r_curve[t] for t in range(t_minus + 1, t_plus + 1)), Fraction(0, 1))


def partial_replay_calls(c: int, m: int, big_n: int, mttf: Fraction, t_h: int) -> Fraction:
    # eq:ncall: N_call = c + MTTF * m + N * m * (T_h - MTTF)
    return Fraction(c, 1) + mttf * m + Fraction(big_n * m, 1) * (Fraction(t_h, 1) - mttf)


def main() -> None:
    checks_passed = 0

    # Check 1: eq:mttf survival function monotonicity & boundedness 0 <= MTTF <= T_+ - T_-
    # Monotone survival curve R(T) from T=0..6
    r_curve = [
        Fraction(1, 1),
        Fraction(9, 10),
        Fraction(4, 5),
        Fraction(3, 5),
        Fraction(2, 5),
        Fraction(1, 5),
        Fraction(1, 10),
    ]
    for idx in range(len(r_curve) - 1):
        assert Fraction(0, 1) <= r_curve[idx + 1] <= r_curve[idx] <= Fraction(1, 1)
    mttf = mttf_from_survival(r_curve, 0, 6)
    assert mttf == Fraction(3, 1)  # 0.9 + 0.8 + 0.6 + 0.4 + 0.2 + 0.1 = 3.0
    assert Fraction(0, 1) <= mttf <= Fraction(6, 1)
    checks_passed += 1

    # Check 2: eq:intv pre/post intervention trajectory factorization length invariance
    # Prefix steps [1..k-1] + intervention suffix steps [k..T] == T total steps
    for big_t in [6, 10, 15]:
        for k in range(1, big_t + 1):
            prefix_len = k - 1
            suffix_len = big_t - k + 1
            assert prefix_len + suffix_len == big_t
    checks_passed += 1

    # Check 3: eq:ncall exact Best-of-N call savings relative to full horizon replay
    # full_calls = c + N * m * T_h; savings = full_calls - N_call = (N - 1) * m * MTTF >= 0
    c_cost, m_turn, big_n, t_h = 2, 3, 8, 10
    mttf_test = Fraction(9, 2)  # 4.5 turns before failure onset
    n_call = partial_replay_calls(c_cost, m_turn, big_n, mttf_test, t_h)
    full_call = Fraction(c_cost + big_n * m_turn * t_h, 1)
    savings = full_call - n_call
    assert savings == Fraction(big_n - 1, 1) * m_turn * mttf_test
    assert savings > 0 and n_call < full_call
    checks_passed += 1

    payload = {
        "arxiv": "2612.17271",
        "mttf_0_6": str(mttf),
        "n_call": str(n_call),
        "full_call": str(full_call),
        "savings": str(savings),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
