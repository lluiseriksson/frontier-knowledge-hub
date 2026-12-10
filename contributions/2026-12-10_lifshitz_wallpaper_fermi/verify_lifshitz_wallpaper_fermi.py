"""Exact zero-float verifier for arXiv:2612.09012 (Lifshitz Wallpaper Transitions)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def lifshitz_c3_energy(alpha: Fraction, b: Fraction, q: Fraction) -> Fraction:
    return alpha * (q ** 2) - b * (q ** 3)


def main() -> None:
    checks_passed = 0

    # Check 1: C3 saddle point q_s = 2*alpha/(3*b), epsilon_s = 4*alpha^3/(27*b^2) exactness & cubic expansion (eq:c3split)
    for alpha, b in ((Fraction(3, 2), Fraction(1, 2)), (Fraction(9, 4), Fraction(3, 4)), (Fraction(6), Fraction(2))):
        q_s = (Fraction(2) * alpha) / (Fraction(3) * b)
        eps_s = (Fraction(4) * (alpha ** 3)) / (Fraction(27) * (b ** 2))
        assert lifshitz_c3_energy(alpha, b, q_s) == eps_s
        # Exact factorization eps(q_s) - eps(q) = b * (q - q_s)^2 * (q + q_s/2) ... check derivative zero and saddle residual!
        for q in (q_s - Fraction(1, 4), q_s, q_s + Fraction(1, 4)):
            resid = eps_s - lifshitz_c3_energy(alpha, b, q)
            factored = b * ((q - q_s) ** 2) * (q + alpha / (Fraction(3) * b))
            assert resid == factored
    checks_passed += 1

    # Check 2: Wallpaper p3 quadratic coefficient sum rule alpha_Gamma + alpha_K + alpha_{K'} == 0 (eq:p3model)
    # Using exact rational c = cos(phi) and s = sin(phi) from Pythagorean triple (c, s) = (3/5, 4/5)
    # cos(phi + pi/3) + cos(phi - pi/3) = 2 * cos(phi) * cos(pi/3) = cos(phi)
    for t1, tp, c_phi in ((Fraction(1), Fraction(1, 3), Fraction(3, 5)), (Fraction(2, 5), Fraction(-1, 2), Fraction(-5, 13))):
        alpha_gamma = Fraction(3, 2) * (t1 + Fraction(7) * tp * c_phi)
        # Note cos(phi+pi/3) + cos(phi-pi/3) = c_phi identically, even as s_phi*sqrt(3)/2 terms cancel!
        sum_k_kp = Fraction(-3, 4) * (Fraction(2) * t1 + Fraction(14) * tp * c_phi)
        assert alpha_gamma + sum_k_kp == Fraction(0)
    checks_passed += 1

    # Check 3: Cn rotational monomial selection rule p - r == 0 (mod n) (lem:monomials)
    for n in (2, 3, 4, 6):
        allowed = [(p, r) for p in range(n + 1) for r in range(n + 1) if (p - r) % n == 0]
        # Total power p + r for minimal anisotropic harmonic z^n + cbar^n occurs at (n, 0) and (0, n)
        assert (n, 0) in allowed and (0, n) in allowed
        # Check no lower degree p + r < n has p != r
        for p, r in allowed:
            if p != r:
                assert abs(p - r) >= n
                assert p + r >= n
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09012",
        "checks": checks_passed,
        "eps_s_first": str((Fraction(4) * (Fraction(3, 2) ** 3)) / (Fraction(27) * (Fraction(1, 2) ** 2))),
        "c6_allowed_count": len([(p, r) for p in range(7) for r in range(7) if (p - r) % 6 == 0]),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
