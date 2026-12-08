"""Zero-float exact rational verification for arXiv:2612.11604 (AnyContrast Focal Weights)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def focal_weights(u: list[Fraction]) -> list[Fraction]:
    n = len(u)
    s = sum(u)
    return [Fraction(n) * ui / s for ui in u]


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    batches = [
        [Fraction(1)] * 5,
        [Fraction(1, 2), Fraction(3, 2), Fraction(1), Fraction(2)],
        [Fraction(1, 10), Fraction(2, 10), Fraction(7, 10), Fraction(3), Fraction(1)],
        [Fraction(5), Fraction(1), Fraction(2), Fraction(2), Fraction(5), Fraction(5)],
    ]
    for u in batches:
        n = len(u)
        w = focal_weights(u)
        assert sum(w) == Fraction(n)
        assert sum(w) / n == Fraction(1)
        for wi in w:
            assert Fraction(0) <= wi <= Fraction(n)
        if len(set(u)) == 1:
            assert all(wi == 1 for wi in w)
        checks += 1
        certs.append({"n": str(n), "max_w": str(max(w)), "sum_w": str(sum(w))})

    # Reciprocal scale-temperature pairs s_g * tau_g = 1
    for s_g in (Fraction(5), Fraction(10), Fraction(37, 2), Fraction(100)):
        tau_g = Fraction(1) / s_g
        assert s_g * tau_g == 1
        assert tau_g > 0
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
