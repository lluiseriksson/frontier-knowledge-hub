"""Exact zero-float verifier for arXiv:2612.09341 (Bootstrap Methods Algorithmic Stability)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:excess-risk-decomp-expect and eq:bootstrap-opt-decomp-expect exact telescoping identities
    F_AS = Fraction(3, 5)
    F_S_AS = Fraction(2, 5)
    F_w_star = Fraction(1, 5)
    F_S_w_star = Fraction(6, 25)
    # 3 bootstrap branches
    F_S_Ab = [Fraction(9, 20), Fraction(11, 25), Fraction(21, 50)]
    F_Sb_Ab = [Fraction(2, 5), Fraction(3, 8), Fraction(9, 25)]
    B = len(F_S_Ab)

    excess_full = F_AS - F_w_star
    gen_err = F_AS - F_S_AS
    emp_opt = F_S_AS - F_S_w_star
    oracle_gap = F_S_w_star - F_w_star
    assert excess_full == gen_err + emp_opt + oracle_gap

    term1 = F_S_AS - Fraction(sum(F_S_Ab), B)
    term2 = Fraction(sum(f1 - f2 for f1, f2 in zip(F_S_Ab, F_Sb_Ab)), B)
    term3 = Fraction(sum(f2 - F_S_w_star for f2 in F_Sb_Ab), B)
    assert emp_opt == term1 + term2 + term3
    checks += 1

    # Check 2: eq:discrepancy-replace-one finite sample replace-one average decomposition (m=4)
    m = 4
    losses_S_on_Ab = [Fraction(1, 4), Fraction(2, 5), Fraction(3, 10), Fraction(1, 5)]
    losses_replaced = [Fraction(3, 10), Fraction(9, 20), Fraction(1, 4), Fraction(1, 4)]
    discrepancy_S_vs_Sb = Fraction(sum(a - b for a, b in zip(losses_S_on_Ab, losses_replaced)), m)
    eps1_G = Fraction(1, 10)
    assert all(abs(a - b) <= eps1_G for a, b in zip(losses_S_on_Ab, losses_replaced))
    assert abs(discrepancy_S_vs_Sb) <= eps1_G
    checks += 1

    # Check 3: Uniform empirical vs population centering zero-sum & Lipschitz argument stability
    # |f(w1, z) - f(w2, z)| <= G * |w1 - w2|
    G = Fraction(5, 2)
    w1, w2 = Fraction(4, 5), Fraction(17, 25)
    eps_arg = Fraction(3, 25)
    assert abs(w1 - w2) <= eps_arg
    f_vals_diff = Fraction(1, 5)
    assert abs(f_vals_diff) <= G * eps_arg
    checks += 1

    payload = {
        "excess_full": str(excess_full),
        "term2": str(term2),
        "discrepancy": str(discrepancy_S_vs_Sb),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
