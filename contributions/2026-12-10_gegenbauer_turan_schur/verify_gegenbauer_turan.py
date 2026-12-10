"""Exact zero-float verifier for arXiv:2612.09362 (Schur Stability of Gegenbauer Turan Expressions)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def gegenbauer_poly_eval(k_max: int, lam: Fraction, z: Fraction) -> list[Fraction]:
    """Evaluate C_0^(lam)(z) .. C_{k_max}^(lam)(z) via exact recurrence."""
    vals: list[Fraction] = [Fraction(1)]
    if k_max == 0:
        return vals
    vals.append(2 * lam * z)
    for k in range(2, k_max + 1):
        c_k = (2 * (k + lam - 1) * z * vals[k - 1] - (k + 2 * lam - 2) * vals[k - 2]) / k
        vals.append(c_k)
    return vals


def main() -> None:
    checks = 0

    # Check 1: Exact explicit low-degree formulas C_0, C_1, C_2, C_3 and parity C_k(-z) == (-1)^k C_k(z)
    for lam in [Fraction(3, 2), Fraction(2, 1), Fraction(5, 2), Fraction(1, 3)]:
        for z in [Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(-5, 3)]:
            c = gegenbauer_poly_eval(5, lam, z)
            c_neg = gegenbauer_poly_eval(5, lam, -z)
            assert c[0] == Fraction(1)
            assert c[1] == 2 * lam * z
            assert c[2] == -lam + 2 * lam * (1 + lam) * (z ** 2)
            assert c[3] == -2 * lam * (1 + lam) * z + Fraction(4, 3) * lam * (1 + lam) * (2 + lam) * (z ** 3)
            for k in range(6):
                assert c_neg[k] == ((-1) ** k) * c[k]
            # Minimal Turan determinant identity eq:minimal
            turan_1 = c[1] ** 2 - c[0] * c[2]
            assert turan_1 == lam * (1 + 2 * (lam - 1) * (z ** 2))
    checks += 1

    # Check 2: Thm main vs Thm reverse on real |z| >= 1: Turan difference C_k^2 - C_{k-1} C_{k+1}
    for z in [Fraction(1, 1), Fraction(5, 4), Fraction(2, 1)]:
        for lam in [Fraction(3, 2), Fraction(2, 1), Fraction(3, 1)]:
            c = gegenbauer_poly_eval(6, lam, z)
            for k in range(1, 6):
                delta = c[k] ** 2 - c[k - 1] * c[k + 1]
                assert delta >= 0
                if z > 1 or lam > Fraction(3, 2) or k > 1:
                    assert delta > 0
        # Reverse Turan inequality for 0 < lam <= 1/2 and z > 1
        for lam in [Fraction(1, 4), Fraction(1, 2)]:
            c_rev = gegenbauer_poly_eval(6, lam, Fraction(2, 1))
            for k in range(1, 6):
                assert c_rev[k] ** 2 - c_rev[k - 1] * c_rev[k + 1] < 0
    checks += 1

    # Check 3: Partition dominance difference prod C_{beta_r} - prod C_{alpha_r} at x >= 1
    # Take partitions alpha = (3, 1) > beta = (2, 2) of 4, and lambda = 2, z = 2
    lam_d, z_d = Fraction(2), Fraction(2)
    c_dom = gegenbauer_poly_eval(4, lam_d, z_d)
    diff_4 = c_dom[2] * c_dom[2] - c_dom[3] * c_dom[1]
    assert diff_4 > 0
    # Special case lambda = 3/2, (l,i,j,k) = (0,1,1,2) has C_1^2 - C_0 C_2 = (3/2)(1 + z^2), roots at z = +-i
    c_edge = gegenbauer_poly_eval(2, Fraction(3, 2), Fraction(1, 1))
    assert c_edge[1] ** 2 - c_edge[0] * c_edge[2] == Fraction(3)
    checks += 1

    payload = {
        "c3_lam3_2_z2": str(gegenbauer_poly_eval(3, Fraction(3, 2), Fraction(2))[3]),
        "turan_diff_lam2_z2_k2": str(diff_4),
        "edge_val": str(c_edge[1] ** 2 - c_edge[0] * c_edge[2]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
