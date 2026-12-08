"""Zero-float exact rational verification for arXiv:2612.11601 (Adjusted Balanced Accuracy)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def adj_ba_via_ba(recall: Fraction, spec: Fraction) -> Fraction:
    ba = (recall + spec) / 2
    return Fraction(100) * (Fraction(2) * ba - Fraction(1))


def adj_ba_direct(recall: Fraction, spec: Fraction) -> Fraction:
    return Fraction(100) * (recall + spec - Fraction(1))


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []
    grid = [Fraction(k, 4) for k in range(5)]
    for r in grid:
        for s in grid:
            v1 = adj_ba_via_ba(r, s)
            v2 = adj_ba_direct(r, s)
            assert v1 == v2
            assert Fraction(-100) <= v1 <= Fraction(100)
            if r + s == 1:
                assert v1 == 0
            if r == 1 and s == 1:
                assert v1 == 100
            if r == 0 and s == 0:
                assert v1 == -100
            checks += 1
            if r in (Fraction(0), Fraction(1, 2), Fraction(1)) and s in (Fraction(0), Fraction(1)):
                certs.append({"r": str(r), "s": str(s), "adj_ba": str(v1)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
