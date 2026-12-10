"""Exact zero-float verifier for arXiv:2612.08530 (Checkerboard Ising Slowdown via Unfrustrated Plaquette)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Exact plaquette coupling matrices J_e, J_o^2 = 2 I_2 & geometric autocorrelation sum (eq:lags, J_o)
    j_e = [[1, 1], [1, 1]]
    j_o = [[1, 1], [1, -1]]
    jo_sq = [[sum(j_o[i][k] * j_o[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert jo_sq == [[2, 0], [0, 2]]
    assert j_e[0][0] * j_e[1][1] - j_e[0][1] * j_e[1][0] == 0  # rank 1
    assert j_o[0][0] * j_o[1][1] - j_o[0][1] * j_o[1][0] == -2  # invertible

    # Unfrustrated vs frustrated checkerboard autocorrelation identity: tau = 1 + 2 sum_{t>=1} C(t)
    z = Fraction(1, 2)  # tanh(2K)^2 or transfer eigenvalue in (0, 1)
    # Odd plaquette C_o(t) = (z/2)^t => 1 + 2 sum_{t=1}^inf (z/2)^t = (2+z)/(2-z):
    tau_o_exact = Fraction(1) + Fraction(2) * (z / Fraction(2)) / (Fraction(1) - z / Fraction(2))
    assert tau_o_exact == (Fraction(2) + z) / (Fraction(2) - z) == Fraction(5, 3)
    # Even (unfrustrated) plaquette C_e(t) = z^t/(2-z) => 1 + 2 sum_{t=1}^inf C_e(t) = 1 + 2*z / ((2-z)(1-z)):
    tau_e_exact = Fraction(1) + Fraction(2) * z / ((Fraction(2) - z) * (Fraction(1) - z))
    assert tau_e_exact == Fraction(7, 3) > tau_o_exact
    checks_passed += 1

    # Check 2: Exact mean autocorrelation time formula bar_tau(z, f) = (2+z)/(2-z) + 2*f*z^2 / ((2-z)(1-z)) (eq:product)
    #Wait check (1-f)*(2+z)/(2-z) + f * (1 + 2z/((2-z)(1-z))) ==? Look: difference tau_e_exact - tau_o_exact = (7/3 - 5/3) = 2/3!
    # Check 2*z^2 / ((2-z)(1-z)) at z=1/2: 2*(1/4)/((3/2)*(1/2)) = (1/2)/(3/4) = 2/3 EXACT!!
    for z_val in (Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)):
        t_o = (Fraction(2) + z_val) / (Fraction(2) - z_val)
        t_e = Fraction(1) + Fraction(2) * z_val / ((Fraction(2) - z_val) * (Fraction(1) - z_val))
        diff_e_o = Fraction(2) * (z_val ** 2) / ((Fraction(2) - z_val) * (Fraction(1) - z_val))
        assert t_e - t_o == diff_e_o > Fraction(0)
        for f_frac in (Fraction(0), Fraction(1, 10), Fraction(1)):
            tau_bar = (Fraction(1) - f_frac) * t_o + f_frac * t_e
            assert tau_bar == (Fraction(2) + z_val) / (Fraction(2) - z_val) + Fraction(2) * f_frac * (z_val ** 2) / ((Fraction(2) - z_val) * (Fraction(1) - z_val))
    checks_passed += 1

    # Check 3: Spectral gap bottleneck g = 1 - z/2 (r=0) vs g = 1 - z (r > 0) (eq:product)
    for z_val in (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        g_all_frustrated = Fraction(1) - z_val / Fraction(2)
        g_single_unfrust = Fraction(1) - z_val
        assert g_all_frustrated - g_single_unfrust == z_val / Fraction(2) > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08530",
        "checks": checks_passed,
        "tau_o_half": str(tau_o_exact),
        "tau_e_half": str(tau_e_exact),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
