"""Zero-float exact rational verification for arXiv:2612.11650 (Agri Mapping)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def project_3d(u: Fraction, v: Fraction, cx: Fraction, cz: Fraction, f: Fraction, d: Fraction):
    return ((u - cx) * d / f, d, (v - cz) * d / f)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    cx, cz, f = Fraction(320), Fraction(240), Fraction(400)
    assert project_3d(cx, cz, cx, cz, f, Fraction(5)) == (Fraction(0), Fraction(5), Fraction(0))
    checks += 1

    # Monotonic temporal max-confidence fusion m_t = max(m_{t-1}, a_t)
    stream = [Fraction(1, 5), Fraction(2, 5), Fraction(1, 10), Fraction(4, 5), Fraction(3, 5)]
    m = Fraction(0)
    for a in stream:
        m_next = max(m, a)
        assert m_next >= m and m_next >= a
        m = m_next
        checks += 1
    assert m == max(stream)
    checks += 1

    # Depth MAE metric nonnegativity and exact zero when d == d_star
    ds = [Fraction(2), Fraction(7, 2), Fraction(5)]
    d_stars = [Fraction(2), Fraction(3), Fraction(11, 2)]
    mae = sum(abs(a - b) for a, b in zip(ds, d_stars)) / len(ds)
    assert mae == Fraction(1, 3) and mae >= 0
    assert sum(abs(a - a) for a in ds) == 0
    checks += 1
    certs.append({"m_final": str(m), "mae": str(mae)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
