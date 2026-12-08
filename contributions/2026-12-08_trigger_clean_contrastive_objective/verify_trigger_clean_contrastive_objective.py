"""Zero-float exact rational verification for arXiv:2612.11588 (Obfuscation Prompt Injections)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def alpha_ramp(t: int, T: int) -> Fraction:
    return min(Fraction(1), Fraction(2 * t, T))


def total_loss(l_ce: Fraction, l_kl_clean: Fraction, l_kl_post: Fraction, alpha: Fraction) -> Fraction:
    beta = Fraction(1, 10)
    return l_ce + alpha * (l_kl_clean + beta * l_kl_post)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []
    T = 100
    prev = Fraction(-1)
    for t in range(0, T + 1, 10):
        a = alpha_ramp(t, T)
        assert Fraction(0) <= a <= Fraction(1)
        assert a >= prev
        if 2 * t >= T:
            assert a == Fraction(1)
        prev = a
        L = total_loss(Fraction(7, 5), Fraction(2, 3), Fraction(1, 2), a)
        assert L >= Fraction(7, 5)
        assert L <= Fraction(7, 5) + Fraction(2, 3) + Fraction(1, 20)
        checks += 1
        certs.append({"t": str(t), "alpha": str(a), "L": str(L)})

    # Contrastive margin hinge bounds
    m = Fraction(3, 2)
    for p_trig, p_clean, expect_zero in [
        (Fraction(2), Fraction(0), True),
        (Fraction(3, 2), Fraction(0), True),
        (Fraction(1), Fraction(1), False),
        (Fraction(0), Fraction(1), False),
    ]:
        delta = p_trig - p_clean
        hinge = max(Fraction(0), m - delta)
        assert (hinge == 0) == expect_zero
        assert hinge >= 0
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
