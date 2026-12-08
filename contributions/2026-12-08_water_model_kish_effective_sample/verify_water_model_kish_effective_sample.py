"""Zero-float exact rational verification for arXiv:2612.11592 (Water Model Kish Ratio)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def kish_fraction(weights: list[Fraction]) -> Fraction:
    n = len(weights)
    s1 = sum(weights)
    s2 = sum(w * w for w in weights)
    return (s1 * s1) / (Fraction(n) * s2)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    cases = [
        [Fraction(1)] * 6,
        [Fraction(1, 2), Fraction(3, 2), Fraction(1), Fraction(2), Fraction(1, 4), Fraction(5, 4)],
        [Fraction(10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)],
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(3, 4), Fraction(3, 4), Fraction(3, 4)],
    ]
    for w in cases:
        n = len(w)
        f = kish_fraction(w)
        assert Fraction(1, n) <= f <= Fraction(1)
        if len(set(w)) == 1:
            assert f == Fraction(1)
        checks += 1
        certs.append({"n": str(n), "f": str(f)})

    # Coordination number penalty gate pos(1 - n_i / n_*)^4 >= 0, zero for n_i >= n_*
    n_star = Fraction(4)
    for ni in (Fraction(0), Fraction(2), Fraction(4), Fraction(5)):
        gate = max(Fraction(0), Fraction(1) - ni / n_star) ** 4
        assert gate >= 0
        if ni >= n_star:
            assert gate == 0
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
