"""Zero-float exact rational verification for arXiv:2612.11688 (Grounded SQL)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def gdm_indicator(dm_base: int, dm_copy_ok: bool, tables_grounded: bool) -> int:
    return 1 if (dm_base == 1 and dm_copy_ok and tables_grounded) else 0


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    datasets = [
        [(1, True, True), (1, False, True), (1, True, False), (0, False, True)],
        [(1, True, True), (1, True, True), (1, True, True)],
        [(1, False, False), (1, False, False), (0, True, True)],
    ]
    for rows in datasets:
        n = len(rows)
        dms = [dm for dm, _, _ in rows]
        gdms = [gdm_indicator(dm, cp, tg) for dm, cp, tg in rows]
        for d, g in zip(dms, gdms):
            assert g <= d
            assert d - g in (0, 1)
        dm_rate = Fraction(sum(dms), n)
        gdm_rate = Fraction(sum(gdms), n)
        u_rate = Fraction(sum(d - g for d, g in zip(dms, gdms)), n)
        assert u_rate == dm_rate - gdm_rate
        assert Fraction(0) <= u_rate <= dm_rate <= Fraction(1)
        checks += 1
        certs.append({"dm": str(dm_rate), "gdm": str(gdm_rate), "U": str(u_rate)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
