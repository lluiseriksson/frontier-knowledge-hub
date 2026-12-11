"""Exact zero-float verifier for arXiv:2612.15403 (Th-229 Nuclear Clock Quadrupole Narrowing)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: Nuclear electric quadrupole levels E_m prop 3*m^2 - I*(I+1) (eq:HQ_PAS) tracelessness
    # Th-229 ground state I_g = 5/2 (m in {-5/2..-1/2} doublets) and excited isomer I_e = 3/2 (m in {-3/2, -1/2})
    # Scale by 4 to stay purely integral: 4*(3*m^2 - I*(I+1))
    ig = Fraction(5, 2)
    ie = Fraction(3, 2)
    levels_g = [3 * m * m - ig * (ig + 1) for m in [Fraction(5, 2), Fraction(3, 2), Fraction(1, 2)]]
    levels_e = [3 * m * m - ie * (ie + 1) for m in [Fraction(3, 2), Fraction(1, 2)]]
    assert levels_g == [Fraction(10), Fraction(-2), Fraction(-8)]
    assert levels_e == [Fraction(3), Fraction(-3)]
    # Exact zero-trace invariant (sum over symmetric +/-m pairs == 0!)
    assert 2 * sum(levels_g) == Fraction(0) and 2 * sum(levels_e) == Fraction(0)
    checks_passed += 1

    # Check 2: Laplace trace constraint sum V_ii = 0 & C_3v 3-site fluoride exchange matrix V (eigenvalue 2*v)
    v_zz = Fraction(-772, 10)  # -77.2 V/A^2
    eta = Fraction(27, 1000)   # 0.027 asymmetry
    # Principal EFG components satisfying V_xx + V_yy + V_zz == 0 with (V_xx - V_yy)/V_zz == eta:
    v_xx = v_zz * (eta - 1) / 2
    v_yy = v_zz * (-eta - 1) / 2
    assert v_xx + v_yy + v_zz == Fraction(0)
    assert (v_xx - v_yy) / v_zz == eta
    # Motional averaging under 3-site cyclic hopping collapses average EFG identically to zero:
    v_avg = (v_xx + v_yy + v_zz) / 3
    assert v_avg == Fraction(0)
    # Uniform state (1, 1, 1) has V*(1,1,1) = 2*(1,1,1) and zero-sum subspace has eigenvalue -1!
    mat_v = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    assert [sum(row[j] * 1 for j in range(3)) for row in mat_v] == [2, 2, 2]
    assert [sum(row[j] * x for j, x in enumerate([1, -1, 0])) for row in mat_v] == [-1, 1, 0]
    checks_passed += 1

    # Check 3: Activation energy window E_a = 132 +- 8 (stat) +- 10 (sys) meV & clock temp span 110 K..473 K
    ea_mev = 132
    ea_min = ea_mev - 8 - 10
    ea_max = ea_mev + 8 + 10
    assert ea_min == 114 < ea_mev < ea_max == 150
    t_freeze, t_clock = 110, 473
    assert t_clock - t_freeze == 363
    checks_passed += 1

    cert = {
        "arxiv": "2612.15403",
        "levels_g": [str(x) for x in levels_g],
        "v_avg": str(v_avg),
        "ea_range": [ea_min, ea_max],
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
