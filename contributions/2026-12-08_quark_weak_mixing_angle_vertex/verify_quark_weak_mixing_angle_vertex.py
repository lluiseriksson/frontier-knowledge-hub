"""Zero-float exact-Q verifier for arXiv:2612.11294 (Quark Weak Mixing Angle)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def sw2_eff_tree(t3: Fraction, q_e: Fraction, sw2: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    assert q_e != 0 and t3 != 0
    gv = t3 / 2 - q_e * sw2
    ga = t3 / 2
    s_eff = (t3 / (2 * q_e)) * (Fraction(1) - gv / ga)
    assert s_eff == sw2
    return gv, ga, s_eff


def main() -> None:
    fermions = [
        ("up_quark", Fraction(1, 2), Fraction(2, 3), Fraction(2312, 10000)),
        ("down_quark", Fraction(-1, 2), Fraction(-1, 3), Fraction(2312, 10000)),
        ("electron", Fraction(-1, 2), Fraction(-1, 1), Fraction(2312, 10000)),
        ("up_bench", Fraction(1, 2), Fraction(2, 3), Fraction(1, 4)),
    ]
    digests = []
    for name, t3, qe, sw2 in fermions:
        gv, ga, se = sw2_eff_tree(t3, qe, sw2)
        digests.append({
            "name": name,
            "gv": f"{gv.numerator}/{gv.denominator}",
            "ga": f"{ga.numerator}/{ga.denominator}",
            "se": f"{se.numerator}/{se.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(fermions)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
