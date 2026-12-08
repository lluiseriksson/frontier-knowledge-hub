"""Zero-float exact rational verification for arXiv:2612.11570 (PartBloom Chamfer)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def l1_dist(a: tuple[Fraction, Fraction, Fraction], b: tuple[Fraction, Fraction, Fraction]) -> Fraction:
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def cd_sum(P: list[tuple[Fraction, Fraction, Fraction]], Q: list[tuple[Fraction, Fraction, Fraction]]) -> Fraction:
    d_pq = sum(min(l1_dist(p, q) for q in Q) for p in P) / len(P)
    d_qp = sum(min(l1_dist(q, p) for p in P) for q in Q) / len(Q)
    return d_pq + d_qp


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    P = [(Fraction(0), Fraction(0), Fraction(0)), (Fraction(1), Fraction(0), Fraction(0)), (Fraction(0), Fraction(1), Fraction(1))]
    Q = [(Fraction(1, 2), Fraction(0), Fraction(0)), (Fraction(1), Fraction(1), Fraction(0))]
    R = [(Fraction(0), Fraction(0), Fraction(2)), (Fraction(2), Fraction(0), Fraction(0))]

    for X in (P, Q, R):
        assert cd_sum(X, X) == 0
        checks += 1

    for X, Y in ((P, Q), (P, R), (Q, R)):
        assert cd_sum(X, Y) == cd_sum(Y, X) > 0
        checks += 1

    # Rigid translation invariance
    t = (Fraction(-3, 4), Fraction(2), Fraction(5, 3))
    P_t = [(p[0] + t[0], p[1] + t[1], p[2] + t[2]) for p in P]
    Q_t = [(q[0] + t[0], q[1] + t[1], q[2] + t[2]) for q in Q]
    assert cd_sum(P_t, Q_t) == cd_sum(P, Q)
    checks += 1

    # Rigid scaling |CD(c*P, c*Q)| == c * CD(P, Q) for c > 0
    c = Fraction(3, 2)
    P_s = [(c * p[0], c * p[1], c * p[2]) for p in P]
    Q_s = [(c * q[0], c * q[1], c * q[2]) for q in Q]
    assert cd_sum(P_s, Q_s) == c * cd_sum(P, Q)
    checks += 1

    certs.append({"cd_PQ": str(cd_sum(P, Q)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
