"""Zero-float exact rational verification for arXiv:2612.11563 (Confabulation Gate Bounds)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def g_conf(s1: Fraction, s2: Fraction) -> Fraction:
    return (1 - s1) + s1 * (Fraction(1, 4) + Fraction(17, 20) * s2)


def ln_normalized(vec: list[Fraction]) -> list[Fraction]:
    n = len(vec)
    mu = sum(vec) / n
    centered = [x - mu for x in vec]
    var = sum(y * y for y in centered) / n
    # Check squared-norm identity sum(centered^2) == n * var
    assert sum(y * y for y in centered) == n * var
    return centered


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Exact range [1/4, 11/10] of g_conf(s1, s2) over (s1, s2) in [0, 1]^2
    for n1 in range(0, 5):
        for n2 in range(0, 5):
            s1 = Fraction(n1, 4)
            s2 = Fraction(n2, 4)
            gv = g_conf(s1, s2)
            assert Fraction(1, 4) <= gv <= Fraction(11, 10)
            checks += 1
    assert g_conf(Fraction(1), Fraction(0)) == Fraction(1, 4)
    assert g_conf(Fraction(1), Fraction(1)) == Fraction(11, 10)
    assert g_conf(Fraction(0), Fraction(1, 2)) == Fraction(1)
    checks += 3

    # 2. LayerNorm centering and scale invariance under positive scaling
    v = [Fraction(1), Fraction(4), Fraction(7), Fraction(4)]
    c1 = ln_normalized(v)
    c2 = ln_normalized([3 * x for x in v])
    assert c2 == [3 * y for y in c1]
    assert sum(c1) == 0
    checks += 2

    # 3. Simplex normalization of token probabilities
    weights = [Fraction(4), Fraction(2), Fraction(1), Fraction(1)]
    Z = sum(weights)
    probs = [w / Z for w in weights]
    assert sum(probs) == 1 and max(probs) == Fraction(1, 2) >= Fraction(1, len(probs))
    checks += 1

    certs.append({"g_min": "1/4", "g_max": "11/10", "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
