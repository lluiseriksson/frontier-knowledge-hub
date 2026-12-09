"""Exact-Q verifier for arXiv:2612.10973 (SAGIN UAV LoS/NLoS convex probability partition)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_sagin_los(e1_exp: Fraction, r_los: Fraction, r_nlos: Fraction) -> dict[str, str]:
    assert e1_exp >= 0 and r_nlos >= 0 and r_los >= r_nlos
    p_los = Fraction(1, 1) / (1 + e1_exp)
    p_nlos = Fraction(1, 1) - p_los
    assert p_los + p_nlos == 1 and Fraction(0, 1) < p_los <= Fraction(1, 1) and p_nlos >= 0
    avg_gain = p_los * r_los + p_nlos * r_nlos
    assert r_nlos <= avg_gain <= r_los
    assert avg_gain == r_nlos + p_los * (r_los - r_nlos)
    return {"p_los": str(p_los), "p_nlos": str(p_nlos), "avg_gain": str(avg_gain)}


def main() -> None:
    cases = [
        (Fraction(1, 3), Fraction(4, 1), Fraction(1, 1)),
        (Fraction(0, 1), Fraction(5, 2), Fraction(1, 2)),
        (Fraction(4, 1), Fraction(3, 1), Fraction(1, 4)),
    ]
    out = [check_sagin_los(*c) for c in cases]
    assert out[0]["p_los"] == "3/4" and out[0]["avg_gain"] == "13/4"
    assert out[1]["p_los"] == "1" and out[1]["avg_gain"] == "5/2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
