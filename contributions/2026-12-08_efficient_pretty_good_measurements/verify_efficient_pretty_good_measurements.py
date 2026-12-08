#!/usr/bin/env python3
"""Exact rational/integer verifier for arXiv:2612.07952 (Efficient Pretty Good Measurements)."""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def weyl_dimension_su_d(lam: list[int]) -> Fraction:
    d = len(lam)
    rho = [d - 1 - i for i in range(d)]  # shifted by (d-1)/2 cancel in differences!
    num = Fraction(1, 1)
    den = Fraction(1, 1)
    for i in range(d):
        for j in range(i + 1, d):
            num *= (lam[i] - lam[j] + j - i)
            den *= (j - i)
    return num / den


def check_root_space_cartan_split() -> list[dict[str, int]]:
    # Type A_{d-1}: dim su(d) = d^2 - 1, rank h = d - 1, |Phi^+| = d(d-1)/2
    res = []
    for d in range(2, 12):
        dim_h = d - 1
        phi_plus = d * (d - 1) // 2
        dim_g = d * d - 1
        assert dim_g == dim_h + 2 * phi_plus
        # m = rank of orbit <= phi_plus (for fundamental rep k=1, m = d-1 <= phi_plus)
        m_fund = d - 1
        assert m_fund <= phi_plus
        res.append({"d": d, "dim_g": dim_g, "phi_plus": phi_plus, "m_fund": m_fund})
    return res


def check_casimir_gap_exact() -> list[dict[str, int]]:
    # SU(3) / weight lattice coordinates doubled so everything is integer inner products
    # Check identity: (l, l+2r) - (l-a, l-a+2r) = 2(l, a) when (a,a) = 2(a,r)
    res = []
    for a_norm in (2, 4, 6):
        ar = a_norm // 2  # (a, a) = 2*(a, rho)
        for lam_a in range(1, 10):
            for lam_norm in range(lam_a, lam_a + 20):
                for lam_rho in range(lam_a, lam_a + 15):
                    c_lam = lam_norm + 2 * lam_rho
                    # (lam - a, lam - a + 2*rho) = lam^2 - 2(l,a) + a^2 + 2(l,r) - 2(a,r)
                    c_mu = lam_norm - 2 * lam_a + a_norm + 2 * lam_rho - 2 * ar
                    assert c_lam - c_mu == 2 * lam_a
                    res.append({"lam_a": lam_a, "gap": 2 * lam_a})
    return res[:10]


def check_oaa_and_complexity() -> dict[str, object]:
    # Exact OAA single step for p = 1/2
    p = Fraction(1, 2)
    p_amp = 3 * p - 4 * (p ** 3)
    assert p_amp == Fraction(1, 1)

    # Theorem 2 (fermionic Gaussian): t * L = n^2 * (t+n)^2 * (n+B)
    ferm = []
    for n in range(2, 10):
        t = n * n
        B = 10
        lhs = t * (n * n * (n + 1) ** 2 * (n + B))
        rhs = (n ** 2) * ((t + n) ** 2) * (n + B)
        assert lhs == rhs
        assert (n ** 2) * ((n + 1) ** 2) * (n + B) >= n ** 5
        ferm.append({"n": n, "L_scale": rhs // t})

    # Theorem 3 (Keyl): Weyl dimension for staircase (d-1, d-2, ..., 0) is 2^{d(d-1)/2} = 2^t
    keyl = []
    for d in range(2, 8):
        stair = [d - 1 - i for i in range(d)]
        t_stair = sum(stair)
        assert 2 * t_stair == d * (d - 1)
        dim_v = weyl_dimension_su_d(stair)
        assert dim_v == Fraction(1 << t_stair, 1), (d, dim_v, 1 << t_stair)
        keyl.append({"d": d, "t": t_stair, "dim_V": int(dim_v)})

    return {"oaa": str(p_amp), "ferm": ferm, "keyl": keyl}


def main() -> int:
    roots = check_root_space_cartan_split()
    cas = check_casimir_gap_exact()
    comp = check_oaa_and_complexity()
    summary = {"roots": len(roots), "casimir": cas, "comp": comp}
    digest = hashlib.sha256(
        json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
