"""Zero-float exact rational verification for arXiv:2612.11585 (Eq. correction)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot3(u: tuple[Fraction, Fraction, Fraction], v: tuple[Fraction, Fraction, Fraction]) -> Fraction:
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def nuisance_correct(
    tz: Fraction,
    tq: tuple[Fraction, Fraction, Fraction],
    q0: tuple[Fraction, Fraction, Fraction],
    beta: tuple[Fraction, Fraction, Fraction],
) -> Fraction:
    diff = (tq[0] - q0[0], tq[1] - q0[1], tq[2] - q0[2])
    return tz - dot3(diff, beta)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []
    q0 = (Fraction(1, 2), Fraction(-1, 4), Fraction(3, 5))
    beta = (Fraction(2, 3), Fraction(-1, 5), Fraction(4, 7))

    # Fixed point when T(q) == q0
    for tz in (Fraction(-3, 2), Fraction(0), Fraction(11, 4)):
        z_star = nuisance_correct(tz, q0, q0, beta)
        assert z_star == tz
        checks += 1

    # Exact linear nuisance shift invariance
    deltas = [
        (Fraction(1, 3), Fraction(-1, 2), Fraction(2, 5)),
        (Fraction(-1, 4), Fraction(3, 8), Fraction(-1, 6)),
        (Fraction(2, 7), Fraction(1, 9), Fraction(5, 11)),
    ]
    for d in deltas:
        tz = Fraction(7, 4)
        tq = (Fraction(4, 5), Fraction(1, 3), Fraction(-2, 5))
        base = nuisance_correct(tz, tq, q0, beta)
        shifted_tz = tz + dot3(d, beta)
        shifted_tq = (tq[0] + d[0], tq[1] + d[1], tq[2] + d[2])
        after = nuisance_correct(shifted_tz, shifted_tq, q0, beta)
        assert base == after
        checks += 1
        certs.append({"base": str(base), "after": str(after)})

    # Zero beta makes correction identity
    for tq in deltas:
        assert nuisance_correct(Fraction(9, 2), tq, q0, (Fraction(0), Fraction(0), Fraction(0))) == Fraction(9, 2)
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
