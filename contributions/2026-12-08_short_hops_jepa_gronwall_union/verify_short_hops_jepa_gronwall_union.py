"""Zero-float exact rational verification for arXiv:2612.11606 (Short Hops JEPA)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def gronwall_closed(e0: Fraction, L: Fraction, w: Fraction, k: int) -> Fraction:
    if L == 1:
        return e0 + k * w
    Lk = L ** k
    return Lk * e0 + w * (Lk - 1) / (L - 1)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # Bernoulli lower bound (1 - delta)^N >= 1 - N * delta
    for delta in (Fraction(0), Fraction(1, 20), Fraction(1, 10), Fraction(1, 4)):
        for N in (1, 2, 4, 8):
            lhs = (Fraction(1) - delta) ** N
            rhs = Fraction(1) - N * delta
            assert lhs >= rhs
            assert Fraction(0) <= lhs <= Fraction(1)
            checks += 1
            if N == 4:
                certs.append({"delta": str(delta), "lhs": str(lhs), "rhs": str(rhs)})

    # Discrete Gronwall recurrence equivalence e_{k+1} = L * e_k + w
    for L in (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)):
        e = Fraction(1, 5)
        w = Fraction(1, 10)
        e0 = e
        for k in range(7):
            assert e == gronwall_closed(e0, L, w, k)
            assert e >= 0
            e = L * e + w
            checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
