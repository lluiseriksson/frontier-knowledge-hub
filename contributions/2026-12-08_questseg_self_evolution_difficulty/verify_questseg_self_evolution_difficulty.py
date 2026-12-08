"""Zero-float exact rational verification for arXiv:2612.11670 (QuestSeg)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def diff_kernel(c: Fraction) -> Fraction:
    return Fraction(4) * c * (Fraction(1) - c)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    for k in range(11):
        c = Fraction(k, 10)
        v = diff_kernel(c)
        gap = Fraction(1) - v
        assert Fraction(0) <= v <= Fraction(1)
        assert gap == (Fraction(2) * c - Fraction(1)) ** 2
        if c == Fraction(1, 2):
            assert v == Fraction(1)
        if c in (Fraction(0), Fraction(1)):
            assert v == Fraction(0)
        assert diff_kernel(Fraction(1) - c) == v
        checks += 1
        if k in (0, 2, 5, 10):
            certs.append({"c": str(c), "diff": str(v)})

    # Ternary reward enclosure {-1, 0, 1}
    for valid, match, expected in [(True, True, 1), (True, False, 0), (False, False, -1)]:
        r = (1 if match else 0) if valid else -1
        assert r == expected and -1 <= r <= 1
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
