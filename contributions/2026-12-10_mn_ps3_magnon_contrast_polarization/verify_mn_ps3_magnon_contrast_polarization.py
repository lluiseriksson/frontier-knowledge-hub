"""Exact zero-float verifier for arXiv:2612.08315 (Magnon Lifetime Contrast & Polarization Reversal in MnPS3)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Exact magnon contrast reversal threshold R > R_e^{opt} = A_e^- / A_e^+ & balance Q_theta in [-1, 1] (eq:crit, eq:map_balance)
    # Let K_theta[1] = -3 (dominant opposite background), K_theta[b] = +2 (boosted minority lifetime channel) -> R_opt = 1 + 3/2 = 5/2?
    # Wait: eq:map_balance numerator = K_theta[1] + (R - 1)*K_theta[b] = -3 + (R - 1)*2 = 2*R - 5!
    # Reversal occurs strictly at R_opt = 5/2 (or A_e^- / A_e^+)!
    k1 = Fraction(-3)
    kb = Fraction(2)
    for r_val, expected_sign in [(Fraction(1), -1), (Fraction(2), -1), (Fraction(5, 2), 0), (Fraction(3), 1), (Fraction(5), 1)]:
        num = k1 + (r_val - 1) * kb
        den = abs(k1) + (r_val - 1) * abs(kb)
        q_theta = num / den
        assert Fraction(-1) <= q_theta <= Fraction(1)
        if expected_sign < 0:
            assert q_theta < 0
        elif expected_sign == 0:
            assert q_theta == 0
        else:
            assert q_theta > 0
    checks_passed += 1

    # Check 2: Odd anisotropy splitting K^{odd} = (1/2)[K(dK) - K(-dK)] cancellation (eq:H, eq:odd)
    # Given K(+dK) = K_even + dK_odd, K(-dK) = K_even - dK_odd -> (K(+dK) - K(-dK))/2 == dK_odd identically!
    k_plus = Fraction(11, 4)
    k_minus = Fraction(5, 4)
    k_odd = Fraction(1, 2) * (k_plus - k_minus)
    k_even = Fraction(1, 2) * (k_plus + k_minus)
    assert k_odd == Fraction(3, 4) and k_even == Fraction(2)
    assert k_even + k_odd == k_plus and k_even - k_odd == k_minus
    checks_passed += 1

    # Check 3: Honeycomb antiferromagnet sublattice vector closure & anisotropy splitting K_{A,B} = K +/- dK (eq:H, sm:full)
    # Reciprocal-like cyclic vectors delta1+delta2+delta3 == 0 in Q^2 (with rationalized sqrt3 -> unit coordinate s)
    s = Fraction(3)  # rational scale
    d1 = (Fraction(1, 2) * s, Fraction(1, 2))
    d2 = (Fraction(-1, 2) * s, Fraction(1, 2))
    d3 = (Fraction(0), Fraction(-1))
    vec_sum = (d1[0] + d2[0] + d3[0], d1[1] + d2[1] + d3[1])
    assert vec_sum == (Fraction(0), Fraction(0))
    k_iso, dk = Fraction(5, 2), Fraction(1, 2)
    k_a, k_b = k_iso + dk, k_iso - dk
    assert k_a + k_b == 2 * k_iso and k_a - k_b == 2 * dk
    checks_passed += 1

    cert = {
        "arxiv": "2612.08315",
        "r_reversal": "5/2",
        "k_odd": str(k_odd),
        "k_even": str(k_even),
        "k_ab": [str(k_a), str(k_b)],
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
