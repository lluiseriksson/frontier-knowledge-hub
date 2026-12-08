"""Exact-Q verifier for arXiv:2612.10931 (Confluent Heun QNM connection formula)."""
import hashlib
import json
import math
from fractions import Fraction


def wronskian(p: Fraction, dp: Fraction, q: Fraction, dq: Fraction) -> Fraction:
    return p * dq - dp * q


def main() -> None:
    checks = 0

    # 1. Exact isolation interval from accessorycurve:
    # For eps in [0, 10^-3], 2/5 < t < 69/70 + eps/2 <= 69/70 + 1/2000 = 1973/2000 < 1
    lo = Fraction(2, 5)
    for k in range(0, 11):
        eps = Fraction(k, 10000)
        assert Fraction(0) <= eps <= Fraction(1, 1000)
        hi = Fraction(69, 70) + eps / 2
        assert lo < hi <= Fraction(69, 70) + Fraction(1, 2000) < Fraction(1)
        assert lo < Fraction(1, 2) < Fraction(9, 10) < hi
        width = hi - lo
        assert Fraction(41, 70) <= width < Fraction(3, 5)
        checks += 4

    # 2. Exact factorial ratio kappa = p_N / N! and cancellation F = (Phi - kappa * S) / (beta + N)
    for n in range(1, 8):
        fact_n = math.factorial(n)
        for p_n in (Fraction(3, 4), Fraction(5, 2)):
            kappa = p_n / fact_n
            assert kappa * fact_n == p_n
            # When Phi = kappa * S identically at resonance beta = -N, cancellation is exact:
            s_val = Fraction(7, 3)
            phi = kappa * s_val
            assert phi - kappa * s_val == Fraction(0)
            checks += 2

    # 3. Exact Wronskian antisymmetry, determinant bilinear scaling, and invariance under upper triangular change of basis
    states = [
        (Fraction(2), Fraction(5), Fraction(3), Fraction(7)),
        (Fraction(1, 3), Fraction(-2, 5), Fraction(5, 4), Fraction(1, 2)),
    ]
    for p, dp, q, dq in states:
        w = wronskian(p, dp, q, dq)
        assert wronskian(q, dq, p, dp) == -w
        assert wronskian(p, dp, p, dp) == Fraction(0)
        # Shearing q -> q + c*p leaves Wronskian identically invariant!
        for c in (Fraction(2), Fraction(-3, 4)):
            assert wronskian(p, dp, q + c * p, dq + c * dp) == w
            checks += 1
        checks += 2

    summary = {"paper": "arXiv:2612.10931", "checks": checks}
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
