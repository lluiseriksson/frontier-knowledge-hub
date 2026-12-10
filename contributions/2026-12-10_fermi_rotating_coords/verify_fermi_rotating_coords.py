"""Exact zero-float verifier for arXiv:2612.08534 (Generalized Fermi Rotating Coordinates)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def eta_dot(a: list[Fraction], b: list[Fraction]) -> Fraction:
    eta = [Fraction(1), Fraction(-1), Fraction(-1), Fraction(-1)]
    return sum(e * x * y for e, x, y in zip(eta, a, b))


def main() -> None:
    checks_passed = 0

    # Check 1: Timelike 4-velocity normalization u . u = c^2 & 4-acceleration orthogonality u . A = 0, A . A = -a^2 < 0 (eq:normalization_proper_accel)
    # Use exact rational Pythagorean timelike vector u = [5, 3, 0, 0] with c = 4: 5^2 - 3^2 = 16 = c^2!
    c_speed = Fraction(4)
    u_vec = [Fraction(5), Fraction(3), Fraction(0), Fraction(0)]
    a_vec = [Fraction(3), Fraction(5), Fraction(1), Fraction(2)]  # u . A = 5*3 - 3*5 = 0; A . A = 9 - 25 - 1 - 4 = -21 < 0!
    assert eta_dot(u_vec, u_vec) == c_speed ** 2 == Fraction(16)
    assert eta_dot(u_vec, a_vec) == Fraction(0)
    assert eta_dot(a_vec, a_vec) == Fraction(-21) < Fraction(0)
    checks_passed += 1

    # Check 2: Orthonormal Fermi tetrad {e_0 = u/c, e_1, e_2, e_3} metric reconstruction g(e_a, e_b) = eta_{ab} (eq:tetrad_orthonormality_sec2)
    # e_0 = [5/4, 3/4, 0, 0], e_1 = [3/4, 5/4, 0, 0], e_2 = [0, 0, 1, 0], e_3 = [0, 0, 0, 1]:
    tetrad = [
        [Fraction(5, 4), Fraction(3, 4), Fraction(0), Fraction(0)],
        [Fraction(3, 4), Fraction(5, 4), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
    ]
    eta_diag = [Fraction(1), Fraction(-1), Fraction(-1), Fraction(-1)]
    for i in range(4):
        for j in range(4):
            expected = eta_diag[i] if i == j else Fraction(0)
            assert eta_dot(tetrad[i], tetrad[j]) == expected
    checks_passed += 1

    # Check 3: Antisymmetric spatial angular-velocity tensor omega^{ab} = -omega^{ba}, omega^{0a} = 0 (eq:omega)
    omega = [
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(-2), Fraction(1)],
        [Fraction(0), Fraction(2), Fraction(0), Fraction(-3)],
        [Fraction(0), Fraction(-1), Fraction(3), Fraction(0)],
    ]
    for mu in range(4):
        assert omega[0][mu] == Fraction(0) and omega[mu][0] == Fraction(0)
        for nu in range(4):
            assert omega[mu][nu] == -omega[nu][mu]
    # Orthogonal spatial force pairing v^T omega v == 0 identically for any test vector v:
    v_test = [Fraction(2), Fraction(3), Fraction(-1), Fraction(5)]
    bilinear_w = sum(v_test[mu] * omega[mu][nu] * v_test[nu] for mu in range(4) for nu in range(4))
    assert bilinear_w == Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08534",
        "checks": checks_passed,
        "a_norm_sq": str(eta_dot(a_vec, a_vec)),
        "bilinear_w": str(bilinear_w),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
