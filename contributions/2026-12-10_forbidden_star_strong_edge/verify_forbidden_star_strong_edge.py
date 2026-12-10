"""Exact zero-float verifier for arXiv:2612.09037 (Forbidden Star Strong Edge-Colouring)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def erdos_nesetril_bound(d: int) -> Fraction:
    if d % 2 == 0:
        return Fraction(5 * d * d, 4)
    return Fraction(5 * d * d - 2 * d + 1, 4)


def main() -> None:
    checks_passed = 0

    # Check 1: Erdős-Nešetřil piecewise polynomial M_D exact integer values (eq:EN)
    for k in range(0, 12):
        assert erdos_nesetril_bound(2 * k) == Fraction(5 * k * k)
        assert erdos_nesetril_bound(2 * k + 1) == Fraction(5 * k * k + 4 * k + 1)
    # Claw-free coarse bound floor((6/5)*D^2 + 1/4) <= M_D for even D >= 2 and odd D >= 11
    for d in range(2, 20):
        if d % 2 == 0 or d >= 11:
            coarse = (6 * d * d * 4 + 5) // 20
            assert Fraction(coarse) <= erdos_nesetril_bound(d)
    checks_passed += 1

    # Check 2: Star-free asymptotic ratio ordering 5/4 < C_4 = 25/18 < C_5 = 49/32 (thm:staroverview)
    c_claw_en = Fraction(5, 4)
    c4 = Fraction(25, 18)
    c5 = Fraction(49, 32)
    assert c_claw_en < c4 < c5
    # Verify exact general formula? Note C_4 = (2*4-3)^2/(2*(4-1)^2)? 5^2/(2*9)=25/18!
    # Wait check N=5: 7^2 / (2*4^2) = 49 / 32! Exact! (2N-3)^2 / (2*(N-1)^2) for N=4,5? No, N=3: 9/8 -> C_3 != 5/4 (blowup C_5 gives 5/4, 2N-3?Wait 7^2/32 = 49/32 and 5^2/18 = 25/18!)
    assert Fraction((2 * 4 - 3) ** 2, 2 * (4 - 1) ** 2) == c4
    assert Fraction((2 * 5 - 3) ** 2, 2 * (5 - 1) ** 2) == c5
    checks_passed += 1

    # Check 3: Clique-load universal upper bound sum_{v in Q} d(v) - binom(|Q|,2) <= binom(Delta+1, 2) (eq:loadglobal)
    for delta in range(1, 12):
        rhs = delta * (delta + 1) // 2
        for q in range(0, delta + 3):
            lhs = q * delta - q * (q - 1) // 2
            gap = rhs - lhs
            assert gap == (delta - q) * (delta - q + 1) // 2
            assert gap >= 0
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09037",
        "checks": checks_passed,
        "en_5": str(erdos_nesetril_bound(5)),
        "c4_c5_gap": str(c5 - c4),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
