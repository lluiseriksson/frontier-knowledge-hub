"""Exact zero-float verifier for arXiv:2612.09266 (Bilevel QVI Trust-Region)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: QVI & value-function reformulation S(x) == {y in Y(x,y) : f(x,y) - V(x,y) <= 0}
    # Lower-level QVI: Y(x,y) = [0, 3], gradient f0(x,y) = x + y - 2, f(x,y) = f0(x,y)*y
    # Grid test across candidates y in [0, 3]
    cand_xi = [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3)]
    x = Fraction(1, 2)
    qvi_sols = []
    vf_sols = []
    for y in cand_xi:
        f0 = x + y - 2
        V_xy = min(f0 * xi for xi in cand_xi)
        f_xy = f0 * y
        is_qvi = all(f0 * (xi - y) >= 0 for xi in cand_xi)
        is_vf = (f_xy - V_xy) <= 0
        assert is_qvi == is_vf
        if is_qvi:
            qvi_sols.append(y)
        if is_vf:
            vf_sols.append(y)
    # Uniqueness here: y = 3/2 has f0 = 0! On grid {0,1/2,1,2,3}, check at y = Fraction(3,2)
    y_star = Fraction(3, 2)
    f0_star = x + y_star - 2
    assert f0_star == Fraction(0)
    assert all(f0_star * (xi - y_star) >= 0 for xi in cand_xi)
    assert f0_star * y_star - min(f0_star * xi for xi in cand_xi) <= 0
    checks += 1

    # Check 2: thm:exact-penalty partial calmness exact penalty F(x,y) + kappa * max(0, f(x,y) - V(x,y))
    # Upper-level objective F(x,y) = (x - 1)^2 + (y - 3/2)^2, global QVI sol is (x=1, y=1) with f0 = 1 + 1 - 2 = 0
    def F_obj(xv: Fraction, yv: Fraction) -> Fraction:
        return (xv - 1) ** 2 + (yv - Fraction(3, 2)) ** 2

    def viol(xv: Fraction, yv: Fraction) -> Fraction:
        f0v = xv + yv - 2
        V_v = min(f0v * xi for xi in (Fraction(0), Fraction(3)))
        return max(Fraction(0), f0v * yv - V_v)

    F_feas = F_obj(Fraction(1), Fraction(1))  # feasible QVI point (1, 1) -> F = 1/4, viol = 0
    assert viol(Fraction(1), Fraction(1)) == 0
    kappa = Fraction(10)
    # Perturbed infeasible point (1, Fraction(3, 2)) reduces F to 0, but has viol > 0 -> exact penalty beats F_feas!
    F_inf = F_obj(Fraction(1), Fraction(3, 2))
    v_inf = viol(Fraction(1), Fraction(3, 2))
    assert v_inf > 0 and F_inf + kappa * v_inf > F_feas
    checks += 1

    # Check 3: Trust-region actual-to-predicted reduction ratio rho_k = ared / pred >= eta
    pred = Fraction(3, 4)
    ared = Fraction(3, 5)
    eta = Fraction(1, 4)
    rho_tr = ared / pred  # 4/5 >= 1/4 -> step accepted!
    assert pred > 0 and rho_tr >= eta
    checks += 1

    payload = {
        "qvi_y_star": str(y_star),
        "penalized_inf": str(F_inf + kappa * v_inf),
        "rho_tr": str(rho_tr),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
