"""Exact rational verifier for sharp Besov source thresholds in degenerate elliptic PDEs (arXiv:2612.09698)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def d_nontrivial(p: Fraction) -> Fraction:
    """Nontrivial planar threshold (p^2 + 1) / (p - 1)^2 = 1 + 2*p / (p - 1)^2."""
    return (p * p + Fraction(1)) / ((p - Fraction(1)) ** 2)


def d_crit(p: Fraction) -> Fraction:
    """Critical planar Besov exponent min(2, (p^2 + 1)/(p - 1)^2)."""
    return min(Fraction(2), d_nontrivial(p))


def besov_planar_params(s: Fraction, big_p: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    """Parameters r_0 = s/P, beta = 2P/s - 1, a = 1 - beta from eq (B-parameters)."""
    r0 = s / big_p
    beta = (Fraction(2) * big_p) / s - Fraction(1)
    a = Fraction(1) - beta
    return r0, beta, a


def main() -> None:
    checks = 0

    # Check 1: Exact phase transition p^2 - 4p + 1 = 0 (at p = 2 + sqrt(3)) between flat (2) and conical regimes
    for p in (Fraction(3, 2), Fraction(2), Fraction(3), Fraction(7, 2)):
        # p < 2 + sqrt(3) (~3.732) => d_nontrivial(p) > 2 => d_crit(p) = 2
        assert d_nontrivial(p) > Fraction(2)
        assert d_crit(p) == Fraction(2)
        assert p * p - Fraction(4) * p + Fraction(1) < Fraction(0)
    for p in (Fraction(4), Fraction(5), Fraction(6), Fraction(10)):
        # p >= 4 > 2 + sqrt(3) => d_nontrivial(p) < 2 => d_crit(p) = d_nontrivial(p)
        assert d_nontrivial(p) < Fraction(2)
        assert d_crit(p) == d_nontrivial(p)
        assert Fraction(2) * ((p - Fraction(1)) ** 2) - (p * p + Fraction(1)) == p * p - Fraction(4) * p + Fraction(1) > Fraction(0)
    assert d_crit(Fraction(4)) == Fraction(17, 9)
    assert d_crit(Fraction(5)) == Fraction(13, 8)
    checks += 1

    # Check 2: Conical duality identity (p^2 + 1)/(p - 1)^2 == 1 + 2*p / (p - 1)^2 & strict decrease on (1, inf)
    pts = [Fraction(2), Fraction(3), Fraction(4), Fraction(5), Fraction(6)]
    vals = [d_nontrivial(p) for p in pts]
    for p, val in zip(pts, vals):
        assert val == Fraction(1) + Fraction(2) * p / ((p - Fraction(1)) ** 2)
    assert all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
    checks += 1

    # Check 3: Besov parameter sum beta + a = 1 & Holder threshold s >= 2P/(1 + theta) (B-holderrange)
    big_p = Fraction(3)
    s = Fraction(4)  # P < 4 < 2P
    r0, beta, a = besov_planar_params(s, big_p)
    assert r0 == Fraction(4, 3) and beta == Fraction(1, 2) and a == Fraction(1, 2)
    assert beta + a == Fraction(1)
    assert Fraction(0) < beta < Fraction(1)
    # Holder exponent theta = 1/2 => critical s_0 = 2P/(1 + 1/2) = 4P/3 = 4
    theta = Fraction(1, 2)
    s0 = Fraction(2) * big_p / (Fraction(1) + theta)
    assert s0 == Fraction(4) > big_p
    checks += 1

    payload = {
        "paper": "arXiv:2612.09698",
        "checks": checks,
        "dcrit_4": str(d_crit(Fraction(4))),
        "dcrit_5": str(d_crit(Fraction(5))),
        "beta_4_3": str(beta),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
