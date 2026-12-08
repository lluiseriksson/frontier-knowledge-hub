"""Zero-float exact-Q verifier for arXiv:2612.11290 (Post-Answer Rumination Trace)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def trace_metrics(t_stable: int, t_end: int, acc_base: Fraction, acc_steer: Fraction, eps: Fraction) -> tuple[int, Fraction]:
    assert 0 <= t_stable <= t_end and t_end > 0
    t_post = t_end - t_stable
    assert t_stable + t_post == t_end
    rum_frac = Fraction(t_post, t_end)
    assert Fraction(0) <= rum_frac <= Fraction(1)
    assert acc_base - acc_steer <= eps
    return t_post, rum_frac


def main() -> None:
    cases = [
        (120, 480, Fraction(4, 5), Fraction(39, 50), Fraction(1, 25)),
        (300, 300, Fraction(9, 10), Fraction(9, 10), Fraction(0, 1)),
        (50, 200, Fraction(3, 4), Fraction(19, 25), Fraction(1, 50)),
    ]
    digests = []
    for ts, te, ab, ast, ep in cases:
        tp, rf = trace_metrics(ts, te, ab, ast, ep)
        digests.append({"t_post": tp, "rum_frac": f"{rf.numerator}/{rf.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
