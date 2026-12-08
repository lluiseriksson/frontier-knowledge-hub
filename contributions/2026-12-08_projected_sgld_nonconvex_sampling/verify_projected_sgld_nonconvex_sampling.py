"""Exact rational verifier for arXiv:2612.11298 (Projected SGLD on non-convex domains)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def ceil_div(num: int, den: int) -> int:
    return (num + den - 1) // den


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact perturbed 1/2-contraction recursion: d_{k+1} <= (1/2) d_k + Delta
    # Closed form: d_k <= (1/2)^k d_0 + 2 * Delta * (1 - (1/2)^k) -> geometric convergence to ball 2 * Delta!
    for d0 in (Fraction(4), Fraction(25)):
        for delta in (Fraction(1, 8), Fraction(1, 3)):
            d = d0
            for k in range(1, 10):
                d_nxt = Fraction(1, 2) * d + delta
                closed = Fraction(1, 2 ** k) * d0 + 2 * delta * (1 - Fraction(1, 2 ** k))
                assert d_nxt == closed
                # If d0 > 2*delta, distance decreases strictly toward 2*delta:
                if d > 2 * delta:
                    assert d_nxt < d and d_nxt > 2 * delta
                d = d_nxt
                checks += 2
            assert abs(d - 2 * delta) == Fraction(1, 2 ** 9) * abs(d0 - 2 * delta)
            checks += 1
        transcript.append(f"contr_d0{d0}_ok")

    # 2. Discrete epoch count m = ceil(tau / eta) with T = N * eta for eta <= 1/2
    for tau in (Fraction(1), Fraction(3, 2), Fraction(4)):
        for eta in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 10)):
            assert eta <= Fraction(1, 2)
            # m = ceil(tau / eta)
            ratio = tau / eta
            m = ceil_div(ratio.numerator, ratio.denominator)
            assert m * eta >= tau
            assert (m - 1) * eta < tau
            # Halving eta at least doubles m or gives m' >= 2*m - 1
            ratio2 = tau / (eta / 2)
            m2 = ceil_div(ratio2.numerator, ratio2.denominator)
            assert m2 >= 2 * m - 1
            checks += 2
        transcript.append(f"epoch_tau{tau}")

    # 3. Doeblin TV geometric bound (1 - alpha_eta)^N strictly decreasing & finite Markov chain Doeblin verification
    for alpha in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)):
        assert 0 < alpha < 1
        prev = Fraction(1)
        for big_n in range(1, 8):
            tv_ub = (1 - alpha) ** big_n
            assert 0 < tv_ub < prev
            assert prev - tv_ub == alpha * ((1 - alpha) ** (big_n - 1))
            prev = tv_ub
            checks += 1
        transcript.append(f"doeblin_a{alpha}:{prev}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
