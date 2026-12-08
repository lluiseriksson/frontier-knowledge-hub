"""Zero-float exact rational verification for arXiv:2612.11598 (EgoIDK Metrics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def youden_delta(abst_u: Fraction, abst_a: Fraction) -> Fraction:
    return abst_u - abst_a


def harmonic_mean(acc_a: Fraction, abst_u: Fraction) -> Fraction:
    if acc_a == 0 or abst_u == 0:
        return Fraction(0)
    return Fraction(2) * acc_a * abst_u / (acc_a + abst_u)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    policies = [
        (Fraction(1), Fraction(0)),       # ideal oracle
        (Fraction(1), Fraction(1)),       # always abstain
        (Fraction(0), Fraction(0)),       # never abstain
        (Fraction(2, 5), Fraction(2, 5)), # input-independent random
        (Fraction(4, 5), Fraction(1, 5)), # strong selector
        (Fraction(3, 4), Fraction(1, 3)),
    ]
    for abst_u, abst_a in policies:
        delta = youden_delta(abst_u, abst_a)
        cov_a = Fraction(1) - abst_a
        assert Fraction(-1) <= delta <= Fraction(1)
        assert Fraction(0) <= cov_a <= Fraction(1)
        if abst_u == abst_a:
            assert delta == 0
        acc_a = cov_a * Fraction(4, 5)
        hm = harmonic_mean(acc_a, abst_u)
        am = (acc_a + abst_u) / 2
        assert Fraction(0) <= hm <= am <= Fraction(1)
        if acc_a == 0 or abst_u == 0:
            assert hm == 0
        checks += 1
        certs.append({"delta": str(delta), "cov": str(cov_a), "hm": str(hm)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
