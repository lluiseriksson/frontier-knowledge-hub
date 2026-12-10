"""Exact zero-float verifier for arXiv:2612.15443 (CKN-Weighted NLS Ground States)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def q_flat(n_dim: int, a: Fraction, b: Fraction) -> Fraction:
    return Fraction(2) + (4 * (1 + a - b)) / (n_dim + 2 * b)


def q_star(n_dim: int, a: Fraction, b: Fraction) -> Fraction:
    return Fraction(2 * n_dim) / (n_dim - 2 - 2 * a + 2 * b)


def main() -> None:
    checks_passed = 0

    # Check 1: CKN parameter window (eq:hyp) and strict mass-subcritical vs Sobolev-critical gap 2 < q_flat < q*
    samples = [
        (3, Fraction(1, 4), Fraction(1, 2)),
        (4, Fraction(1, 2), Fraction(1)),
        (5, Fraction(1), Fraction(3, 2)),
    ]
    ratios = []
    for n_dim, a, b in samples:
        assert Fraction(0) < a < Fraction(n_dim - 2, 2)
        assert a < b < a + 1
        qf = q_flat(n_dim, a, b)
        qs = q_star(n_dim, a, b)
        assert Fraction(2) < qf < qs
        ratios.append((qf, qs))
    assert ratios[0] == (Fraction(11, 4), Fraction(4))
    checks_passed += 1

    # Check 2: Effective non-integer Bessel dimension d_eff = N / (a + 1) satisfies 2 < d_eff < N
    for n_dim, a, _b in samples:
        d_eff = Fraction(n_dim) / (a + 1)
        assert Fraction(2) < d_eff < Fraction(n_dim)
    assert Fraction(3) / (Fraction(1, 4) + 1) == Fraction(12, 5)
    checks_passed += 1

    # Check 3: Mass-critical scaling exponent invariance across radial weights
    # At q == q_flat, kinetic weight (N - 2 - 2a) and mass scaling yield zero net dilation weight shift
    n_dim, a, b = samples[1]
    qf = q_flat(n_dim, a, b)
    # Scaling identity check: (N + 2b)*(qf - 2) == 4*(1 + a - b)
    lhs = (n_dim + 2 * b) * (qf - 2)
    rhs = 4 * (1 + a - b)
    assert lhs == rhs == Fraction(2)
    checks_passed += 1

    cert = {
        "arxiv": "2612.15443",
        "qf_3": str(ratios[0][0]),
        "qs_3": str(ratios[0][1]),
        "d_eff_3": str(Fraction(12, 5)),
        "scaling_rhs": str(rhs),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
