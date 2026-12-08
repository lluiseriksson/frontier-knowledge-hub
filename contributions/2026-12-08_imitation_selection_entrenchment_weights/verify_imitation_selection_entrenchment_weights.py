"""Zero-float exact rational verification for arXiv:2612.11691 (Imitation vs Selection)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def w_imit(p: Fraction) -> Fraction:
    return Fraction(1) - p


def w_rej(p: Fraction, k: int) -> Fraction:
    return (Fraction(1) - (Fraction(1) - p) ** k) * (Fraction(1) - p)


def w_rl(p: Fraction, k: int) -> Fraction:
    return Fraction(k - 1, k) * p * (Fraction(1) - p)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    for k in (2, 3, 4, 8):
        for num in range(1, 5):
            p = Fraction(num, 5)
            wi = w_imit(p)
            wr = w_rej(p, k)
            wl = w_rl(p, k)
            assert Fraction(0) < wr < wi
            assert Fraction(0) < wl <= wr
            # Centered advantage sum over k rollouts == 0 identically
            for m in range(k + 1):
                mean_r = Fraction(m, k)
                adv_sum = m * (Fraction(1) - mean_r) + (k - m) * (Fraction(0) - mean_r)
                assert adv_sum == 0
            checks += 1
            if num == 2 and k in (2, 4):
                certs.append({"k": str(k), "wi": str(wi), "wr": str(wr), "wl": str(wl)})

    # End-point zeros at p = 1 and p = 0
    assert w_imit(Fraction(1)) == 0 and w_rej(Fraction(1), 4) == 0 and w_rl(Fraction(1), 4) == 0
    assert w_rej(Fraction(0), 4) == 0 and w_rl(Fraction(0), 4) == 0 and w_imit(Fraction(0)) == 1
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
