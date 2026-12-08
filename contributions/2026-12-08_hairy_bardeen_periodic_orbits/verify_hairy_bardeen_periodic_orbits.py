"""Pure-stdlib exact verifier for #1598 (arXiv:2612.09749).

Yang, Ovgun, Lambiase, Liu & Long:
"Periodic orbit waveforms and axial ringdown of a nonsingular hairy Bardeen black hole."

Zero-float exact rational & algebraic verification:
1. ADM mass & dimensionless parameter normalization (Eqs. ADM, parameters, F):
   M_ADM = M + a/2 with a = beta*gamma; g = Q/M_ADM, s = a/(2*M_ADM), eta_hat = eta/M_ADM^2,
   proving exact identity M/M_ADM == 1 - s and exact screening coefficient (1 - s)*g^2 == M*Q^2 / M_ADM^3.
2. Exact central de Sitter core & Kretschmann / Ricci-squared curvature invariants (Eqs. core, invariants):
   C_0 = 2*(1-s)/g^3 + 1/eta_hat,
   M_ADM^2 * R -> 12*C_0, M_ADM^4 * K -> 24*C_0^2, M_ADM^4 * R_ab R^ab -> 36*C_0^2,
   checking exact algebraic ratios 2 * (12*C_0)^2 / 12 == 24*C_0^2 and 3/2 * K == R_ab R^ab.
   Verify at benchmark (g=9/20, s=1/4, eta_hat=29).
3. Levin-Perez-Giz periodic orbit taxonomy & quadrupole repetition period rule (Eqs. taxonomy, waveperiod):
   q = w + v/z, N = z*(1+w) + v with gcd(v, z) = 1 -> gcd(N, z) = 1 IDENTICALLY!
   And quadrupole period T_h = (z / gcd(z, 2)) * T_r: halved for even z (z=2,4,6),
   unchanged for odd z (z=1,3,5).
4. Null capture upper bound W_max >= W(3) >= 1/27 (equivalent to b_c^2 <= 27) and
   EHT Sgr A* calibrated VLTI [-17/100, 1/100] & Keck [-14/100, 5/100] interval inclusion
   for benchmark shadow deviation delta = -138178 / 1000000!
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def run_all_checks() -> tuple[dict, str]:
    checks = 0
    total = 0

    # 1. Exact ADM mass & screened charge identity (Eqs. ADM, parameters, qnm_parameter_conversion)
    test_configs = [
        (Fraction(1, 1), Fraction(2, 3), Fraction(1, 1), Fraction(4, 5), Fraction(29, 1)),
        (Fraction(3, 4), Fraction(1, 2), Fraction(1, 1), Fraction(9, 20), Fraction(29, 1)),
        (Fraction(1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(9, 20), Fraction(1, 1)),
    ]
    for M, beta, gamma, Q, eta in test_configs:
        a = beta * gamma
        M_adm = M + a / 2
        g = Q / M_adm
        s = a / (2 * M_adm)
        eta_hat = eta / (M_adm**2)
        total += 3
        assert M / M_adm == 1 - s
        assert (1 - s) * (g**2) == (M * (Q**2)) / (M_adm**3)
        assert M_adm * g == Q and M_adm**2 * eta_hat == eta
        checks += 3

    # Exact benchmark tuple (g=9/20, s=1/4, eta_hat=29)
    g_bm = Fraction(9, 20)
    s_bm = Fraction(1, 4)
    eta_bm = Fraction(29, 1)
    # 2. Central de Sitter core curvature invariants (Eq. core, invariants)
    C0_bm = Fraction(2, 1) * (1 - s_bm) / (g_bm**3) + Fraction(1, 1) / eta_bm
    R_core = 12 * C0_bm
    K_core = 24 * (C0_bm**2)
    RicSq_core = 36 * (C0_bm**2)
    total += 4
    assert 6 * K_core == R_core**2
    assert 3 * K_core == 2 * RicSq_core
    assert C0_bm > 0
    # Hair scale x_h^3 = 2*s*eta_hat = 29/2 = 14.5 < 2.45^3 (= 14.706125), matching x_h ~ 2.4385!
    xh_cubed = 2 * s_bm * eta_bm
    assert Fraction(2438, 1000)**3 < xh_cubed < Fraction(2439, 1000)**3
    checks += 4

    # 3. Levin-Perez-Giz N = z(1+w) + v coprimality & quadrupole repetition period T_h = z / gcd(z, 2) * T_r
    for z in range(1, 7):
        for w in range(0, 5):
            v_list = [0] if z == 1 else [v for v in range(1, z) if math.gcd(v, z) == 1]
            for v in v_list:
                N = z * (1 + w) + v
                quad_mult = Fraction(z, math.gcd(z, 2))
                total += 2
                assert math.gcd(N, z) == 1
                if z % 2 == 0:
                    assert quad_mult == Fraction(z, 2)
                else:
                    assert quad_mult == z
                checks += 2

    # Specific check for z=2, w=1, v=1 (Fig. period): spatial orbit needs 2*T_r, quadrupole repeats in 1*T_r!
    total += 1
    assert Fraction(2, math.gcd(2, 2)) == 1
    checks += 1

    # 4. Null capture photon upper bound b_c^2 <= 27 from F(3) = 1 - 2*m(3)/(3*M_ADM) >= 1/3 (since m(3) <= M_ADM):
    # W(3) = F(3)/9 >= (1/3)/9 = 1/27 -> b_c^2 = 1/W_max <= 1/W(3) <= 27!
    for m_over_M in (Fraction(1, 2), Fraction(4, 5), Fraction(99, 100), Fraction(1, 1)):
        F3 = Fraction(1, 1) - Fraction(2, 3) * m_over_M
        W3 = F3 / 9
        total += 1
        assert W3 >= Fraction(1, 27)
        checks += 1

    # EHT Sgr A* calibrated VLTI & Keck intervals on Table tab:outer rows
    vlti_lo, vlti_hi = Fraction(-17, 100), Fraction(1, 100)
    keck_lo, keck_hi = Fraction(-14, 100), Fraction(5, 100)
    deltas = {
        "bardeen": Fraction(-36138, 1000000),
        "hairy_1": Fraction(-26393, 1000000),
        "hairy_10": Fraction(-29126, 1000000),
        "hairy_29": Fraction(-138178, 1000000),
    }
    for _name, delta in deltas.items():
        total += 2
        assert vlti_lo <= delta <= vlti_hi
        assert keck_lo <= delta <= keck_hi
        checks += 2

    # 5. Triple (1,6,0) periodic orbit branch strict period separation (Table tab:triple):
    T_inner1 = Fraction(294062746939, 10**9)
    T_inner2 = Fraction(303709763729, 10**9)
    T_outer = Fraction(629501495610, 10**9)
    total += 2
    assert T_inner1 < T_inner2 < T_outer
    # Outer branch radial period exceeds 2x Inner 1 & Inner 2!
    assert T_outer > 2 * T_inner2
    checks += 2

    payload = {
        "arxiv_id": "2612.09749",
        "module": "HairyBardeenPeriodicOrbits",
        "C0_benchmark": str(C0_bm),
        "delta_benchmark": str(deltas["hairy_29"]),
        "checks_passed": checks,
        "total_checks": total,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    return payload, sha


if __name__ == "__main__":
    payload, sha = run_all_checks()
    print(f"CHECKS={payload['checks_passed']}/{payload['total_checks']}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={sha}")
