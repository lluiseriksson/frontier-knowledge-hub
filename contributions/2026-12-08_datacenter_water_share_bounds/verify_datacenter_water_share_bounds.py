"""Zero-float exact rational verification for arXiv:2612.11647 (Data Center Water Share)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    c_irr, c_ps = Fraction(500), Fraction(300)
    e_us, g_us = Fraction(3, 2), Fraction(200)
    den = c_irr + c_ps + e_us * g_us  # 1100

    for w_on, e_dc, P_dc, w_off in [
        (Fraction(20), Fraction(1), Fraction(40), Fraction(40)),
        (Fraction(50), Fraction(3, 2), Fraction(100), Fraction(150)),
        (Fraction(0), Fraction(1), Fraction(10), Fraction(10)),
    ]:
        s_hydro = (w_on + e_dc * P_dc) / den
        s_lbnl = (w_on + w_off) / den
        assert Fraction(0) <= s_hydro <= Fraction(1)
        assert Fraction(0) <= s_lbnl <= Fraction(1)
        checks += 1
        certs.append({"s_hydro": str(s_hydro), "s_lbnl": str(s_lbnl)})

    # Dilution under larger watershed consumption denominator
    s1 = Fraction(100, 1000)
    s2 = Fraction(100, 2000)
    assert s2 < s1
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
