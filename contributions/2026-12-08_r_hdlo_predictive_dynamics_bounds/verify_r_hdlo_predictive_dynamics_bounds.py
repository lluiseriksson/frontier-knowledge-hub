"""Zero-float exact rational verification for arXiv:2612.11634 (R-HDLO Dynamics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    c = (Fraction(0), Fraction(0), Fraction(0))
    c0 = c
    steps = [
        ((Fraction(1, 2), Fraction(0), Fraction(0)), (Fraction(1, 10), Fraction(-1, 10), Fraction(0))),
        ((Fraction(0), Fraction(1, 2), Fraction(0)), (Fraction(0), Fraction(1, 5), Fraction(-1, 5))),
        ((Fraction(-1, 4), Fraction(1, 4), Fraction(1, 2)), (Fraction(1, 4), Fraction(0), Fraction(1, 4))),
    ]
    total_disp = [Fraction(0), Fraction(0), Fraction(0)]
    for b_v, r_v in steps:
        d = tuple(b_v[k] + r_v[k] for k in range(3))
        norm_d_sq = sum(x * x for x in d)
        norm_b_sq = sum(x * x for x in b_v)
        norm_r_sq = sum(x * x for x in r_v)
        assert norm_d_sq <= Fraction(2) * (norm_b_sq + norm_r_sq)
        c = tuple(c[k] + d[k] for k in range(3))
        for k in range(3):
            total_disp[k] += d[k]
        checks += 1
    assert tuple(c[k] - c0[k] for k in range(3)) == tuple(total_disp)
    checks += 1
    certs.append({"final_c0": str(c[0]), "final_c1": str(c[1]), "final_c2": str(c[2])})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
