"""Zero-float exact rational verification for arXiv:2612.11620 (KV-Cache Repair)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    cases = [
        (Fraction(3), Fraction(1), Fraction(2, 5), Fraction(4, 5), Fraction(1, 2)),
        (Fraction(5), Fraction(3), Fraction(-1, 3), Fraction(2, 3), Fraction(1, 3)),
        (Fraction(2), Fraction(6), Fraction(1), Fraction(-1), Fraction(3, 5)),
        (Fraction(4), Fraction(4), Fraction(7, 8), Fraction(1, 8), Fraction(2, 5)),
    ]
    for zx, ze, ox, oe, lam_hat in cases:
        lam = zx / (zx + ze)
        o_full = lam * ox + (Fraction(1) - lam) * oe
        assert Fraction(0) <= lam <= Fraction(1)
        assert min(ox, oe) <= o_full <= max(ox, oe)
        oe_star = oe + ((lam - lam_hat) / (Fraction(1) - lam_hat)) * (ox - oe)
        o_repaired = lam_hat * ox + (Fraction(1) - lam_hat) * oe_star
        assert o_repaired == o_full
        checks += 1
        certs.append({"lam": str(lam), "o_full": str(o_full), "oe_star": str(oe_star)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
