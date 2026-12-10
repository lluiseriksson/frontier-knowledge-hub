"""Exact zero-float verifier for arXiv:2612.15464 (EditAnimate Instruction Contrast Parallelogram Identity)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Exact algebraic parallelogram decomposition of paired flow-matching loss (eq [2], eq [5])
    # (1/2) * (||f_a - v_a||^2 + ||f_b - v_b||^2) == ||f_bar - v_bar||^2 + (1/4) * ||Delta_f - Delta_v||^2
    fa = [Fraction(3, 4), Fraction(-1, 2), Fraction(5, 8)]
    fb = [Fraction(-1, 4), Fraction(1, 2), Fraction(1, 8)]
    va = [Fraction(1, 2), Fraction(-1, 3), Fraction(1, 4)]
    vb = [Fraction(0), Fraction(1, 6), Fraction(-1, 8)]
    f_bar = [(a + b) / 2 for a, b in zip(fa, fb)]
    v_bar = [(a + b) / 2 for a, b in zip(va, vb)]
    df = [a - b for a, b in zip(fa, fb)]
    dv = [a - b for a, b in zip(va, vb)]

    lhs = Fraction(1, 2) * sum((a - b) ** 2 + (c - d) ** 2 for a, b, c, d in zip(fa, va, fb, vb))
    shared = sum((x - y) ** 2 for x, y in zip(f_bar, v_bar))
    contrast = sum((x - y) ** 2 for x, y in zip(df, dv))
    rhs = shared + Fraction(1, 4) * contrast
    assert lhs == rhs
    checks_passed += 1

    # Check 2: Instruction-contrast boost scales contrast coefficient from lam/4 to lam/4 + w_delta (eq [5])
    lam = Fraction(4, 5)
    w_delta = Fraction(3, 5)
    total_loss = lam * lhs + w_delta * contrast
    reweighted = lam * shared + (lam / 4 + w_delta) * contrast
    assert total_loss == reweighted
    assert lam / 4 + w_delta == Fraction(4, 5) > lam / 4 == Fraction(1, 5)
    checks_passed += 1

    # Check 3: Multi-guidance decoupling v_hat = v0 + w_R*(vR - v0) + w_T*(vRT - vR) recovers vRT cleanly at w_R = w_T = 1 (eq [4])
    v0, vr, vrt = Fraction(1, 3), Fraction(2, 3), Fraction(5, 6)
    for w_r, w_t in [(Fraction(1), Fraction(1)), (Fraction(0), Fraction(0)), (Fraction(3, 2), Fraction(5, 4))]:
        v_hat = v0 + w_r * (vr - v0) + w_t * (vrt - vr)
        if w_r == 1 and w_t == 1:
            assert v_hat == vrt
        if w_r == 0 and w_t == 0:
            assert v_hat == v0
    checks_passed += 1

    cert = {
        "arxiv": "2612.15464",
        "lhs": str(lhs),
        "total_loss": str(total_loss),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
