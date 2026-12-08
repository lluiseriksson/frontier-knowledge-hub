"""Zero-float exact rational verification for arXiv:2612.11712 (Code Any Shape)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def sq_dist(a: tuple[Fraction, Fraction, Fraction], b: tuple[Fraction, Fraction, Fraction]) -> Fraction:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2


def chamfer(Q: list[tuple[Fraction, Fraction, Fraction]], R: list[tuple[Fraction, Fraction, Fraction]]) -> Fraction:
    d_qr = sum(min(sq_dist(x, y) for y in R) for x in Q) / len(Q)
    d_rq = sum(min(sq_dist(y, x) for x in Q) for y in R) / len(R)
    return Fraction(1, 2) * (d_qr + d_rq)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    A = [(Fraction(0), Fraction(0), Fraction(0)), (Fraction(1), Fraction(0), Fraction(0)), (Fraction(0), Fraction(1), Fraction(0))]
    B = [(Fraction(0), Fraction(0), Fraction(1)), (Fraction(1), Fraction(1), Fraction(0)), (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2))]
    C = [(Fraction(2), Fraction(0), Fraction(0)), (Fraction(0), Fraction(2), Fraction(0))]

    for X in (A, B, C):
        assert chamfer(X, X) == 0
        checks += 1

    for X, Y in ((A, B), (A, C), (B, C)):
        c_xy = chamfer(X, Y)
        c_yx = chamfer(Y, X)
        assert c_xy == c_yx > 0
        d1 = sum(min(sq_dist(x, y) for y in Y) for x in X) / len(X)
        d2 = sum(min(sq_dist(y, x) for x in X) for y in Y) / len(Y)
        assert c_xy >= Fraction(1, 2) * max(d1, d2)
        checks += 2

    # Translation invariance of Chamfer distance under shift t
    shift = (Fraction(3, 2), Fraction(-1), Fraction(4, 3))
    A_sh = [tuple(x[i] + shift[i] for i in range(3)) for x in A]
    B_sh = [tuple(y[i] + shift[i] for i in range(3)) for y in B]
    assert chamfer(A_sh, B_sh) == chamfer(A, B)  # type: ignore[arg-type]
    checks += 1

    certs.append({"chamfer_AB": str(chamfer(A, B)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
