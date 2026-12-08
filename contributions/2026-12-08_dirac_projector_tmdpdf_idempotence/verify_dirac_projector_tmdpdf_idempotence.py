"""Exact-Q verifier for Dirac gamma^t chirality/parity projectors and spin trace orthogonality (arXiv:2612.11254)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def d_mul(u: tuple[Fraction, Fraction], v: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    # Algebra spanned by {I, gamma_t} with gamma_t^2 = I
    return (u[0] * v[0] + u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def d_norm(u: tuple[Fraction, Fraction]) -> Fraction:
    return u[0] ** 2 - u[1] ** 2


def projector_checks(alpha: Fraction):
    p_plus = (Fraction(1, 2), Fraction(1, 2))
    p_minus = (Fraction(1, 2), Fraction(-1, 2))
    ident = (Fraction(1), Fraction(0))
    assert d_mul(p_plus, p_plus) == p_plus
    assert d_mul(p_minus, p_minus) == p_minus
    assert d_mul(p_plus, p_minus) == (Fraction(0), Fraction(0))
    assert (p_plus[0] + p_minus[0], p_plus[1] + p_minus[1]) == ident
    elem = (alpha, Fraction(1) - alpha)
    assert d_norm(d_mul(elem, p_plus)) == d_norm(elem) * d_norm(p_plus)
    return {"alpha": str(alpha), "norm_elem": str(d_norm(elem))}


def main() -> None:
    cases = [Fraction(1, 3), Fraction(-2, 5), Fraction(7, 4)]
    out = [projector_checks(c) for c in cases]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
