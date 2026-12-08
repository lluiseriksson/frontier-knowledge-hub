"""Zero-float exact rational verification for arXiv:2612.11576 (Pharmacovigilance Schedule)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def weight_sched(w_init: Fraction, w_final: Fraction, T: int, e: int) -> Fraction:
    assert T >= 2
    lin = w_init + Fraction(w_final - w_init, T - 1) * e
    return max(w_final, lin)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    for w_init, w_final in ((Fraction(10), Fraction(2)), (Fraction(5, 2), Fraction(1, 2))):
        for T in (5, 11):
            assert weight_sched(w_init, w_final, T, 0) == w_init
            assert weight_sched(w_init, w_final, T, T - 1) == w_final
            prev = w_init
            for e in range(0, T + 4):
                we = weight_sched(w_init, w_final, T, e)
                assert w_final <= we <= prev <= w_init
                if e >= T - 1:
                    assert we == w_final
                prev = we
                checks += 1

    certs.append({"w_e2_T5": str(weight_sched(Fraction(10), Fraction(2), 5, 2)), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
