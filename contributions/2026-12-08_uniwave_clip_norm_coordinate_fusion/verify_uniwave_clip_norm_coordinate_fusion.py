"""Zero-float exact rational verification for arXiv:2612.11656 (UniWAVE)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def clip_val(x: Fraction, lo: Fraction, hi: Fraction) -> Fraction:
    return min(max(x, lo), hi)


def bipolar_norm(x: Fraction, bmin: Fraction, bmax: Fraction) -> Fraction:
    return Fraction(2) * (clip_val(x, bmin, bmax) - bmin) / (bmax - bmin) - Fraction(1)


def coord_fuse(qh: Fraction, qv: Fraction, sh: Fraction, sv: Fraction) -> Fraction:
    return (sh * sh * qh + sv * sv * qv) / (sh * sh + sv * sv)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    bmin, bmax = Fraction(-2), Fraction(6)
    mid = (bmin + bmax) / 2
    assert bipolar_norm(bmin, bmin, bmax) == Fraction(-1)
    assert bipolar_norm(bmax, bmin, bmax) == Fraction(1)
    assert bipolar_norm(mid, bmin, bmax) == Fraction(0)
    prev = Fraction(-2)
    for x in (Fraction(-10), bmin, Fraction(0), mid, Fraction(4), bmax, Fraction(20)):
        v = bipolar_norm(x, bmin, bmax)
        assert Fraction(-1) <= v <= Fraction(1)
        assert v >= prev
        prev = v
        checks += 1

    # Precision coordinate fusion bounds
    for qh, qv, sh, sv in [
        (Fraction(1, 2), Fraction(3, 2), Fraction(3), Fraction(4)),
        (Fraction(-1), Fraction(5), Fraction(2), Fraction(1)),
    ]:
        qf = coord_fuse(qh, qv, sh, sv)
        assert min(qh, qv) <= qf <= max(qh, qv)
        checks += 1
        certs.append({"qf": str(qf)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
