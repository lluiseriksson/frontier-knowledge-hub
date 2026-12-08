"""Zero-float exact rational verification for arXiv:2612.11547 (AI Safety Assurance)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def bt_prob(ux: Fraction, uz: Fraction) -> Fraction:
    return ux / (ux + uz)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Assurance amplification D_N = 1 - (1 - p)^N
    for p in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)):
        prev = Fraction(0)
        for N in range(1, 9):
            dn = Fraction(1) - (Fraction(1) - p) ** N
            assert prev < dn <= 1
            prev = dn
            checks += 1

    # 2. Bradley-Terry preference duality & stochastic transitivity
    scores = [Fraction(2, 3), Fraction(5, 4), Fraction(9, 4), Fraction(7, 2)]
    for i, ux in enumerate(scores):
        assert bt_prob(ux, ux) == Fraction(1, 2)
        checks += 1
        for j, uz in enumerate(scores):
            pxz = bt_prob(ux, uz)
            pzx = bt_prob(uz, ux)
            assert pxz + pzx == 1 and 0 < pxz < 1
            if i <= j:
                assert pxz <= Fraction(1, 2)
            checks += 1

    certs.append({"bt_strong": str(bt_prob(scores[-1], scores[0])), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
