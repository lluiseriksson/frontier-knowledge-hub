#!/usr/bin/env python3
"""
Exact zero-float verification harness for arXiv:2612.10254 (Spontaneous CP Violation
in Split Supersymmetry).
"""

import hashlib
import json
from fractions import Fraction


def c_mul(z1, z2):
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def c_conj(z):
    return (z[0], -z[1])


def c_norm_sq(z):
    return z[0] ** 2 + z[1] ** 2


def c_two_re(z):
    return 2 * z[0]


def v_tree_scaled(r: Fraction, fp, ft, c) -> Fraction:
    # V_tree / M_5^3 = 2*r*|F_phi|^2 + (F_T^* * F_phi - 3*c*F_phi + h.c.)
    #                = 2*r*|F_phi|^2 + 2 * Re((F_T^* - 3*c) * F_phi)
    diff = (c_conj(ft)[0] - 3 * c[0], c_conj(ft)[1] - 3 * c[1])
    return 2 * r * c_norm_sq(fp) + c_two_re(c_mul(diff, fp))


def main() -> None:
    # 1. Exact no-scale supergravity F-term vacuum flatness:
    #    F_phi = 0 implies V_tree = 0 for ALL F_T and ALL c;
    #    F_T = 3 * c^* eliminates the cross term cleanly, making V_tree = 2*r*M_5^3*|F_phi|^2 >= 0!
    r = Fraction(7, 4)
    c = (Fraction(3, 5), Fraction(-4, 5))
    ft_vac = (3 * c_conj(c)[0], 3 * c_conj(c)[1])
    assert v_tree_scaled(r, (Fraction(0), Fraction(0)), ft_vac, c) == 0
    assert v_tree_scaled(r, (Fraction(0), Fraction(0)), (Fraction(11), Fraction(-9)), c) == 0

    # When F_T = 3*c^*, cross term vanishes identically for all F_phi
    fp_samples = [
        (Fraction(1, 2), Fraction(-1, 3)),
        (Fraction(-5, 7), Fraction(2, 9)),
    ]
    v_samples = []
    for fp in fp_samples:
        v_at_vac = v_tree_scaled(r, fp, ft_vac, c)
        expected = 2 * r * c_norm_sq(fp)
        assert v_at_vac == expected > 0
        v_samples.append(str(v_at_vac))

    # 2. Exact F-term saddle cross-term identity:
    #    F_T^* * F_phi - 3*c*F_phi + h.c. = 2 * ((ft_r - 3*c_r)*fp_r + (ft_i + 3*c_i)*fp_i)
    ft_arb = (Fraction(5, 2), Fraction(-7, 3))
    fp_arb = (Fraction(-1, 4), Fraction(3, 8))
    v1 = v_tree_scaled(r, fp_arb, ft_arb, c)
    v2 = 2 * r * c_norm_sq(fp_arb) + 2 * ((ft_arb[0] - 3 * c[0]) * fp_arb[0] + (ft_arb[1] + 3 * c[1]) * fp_arb[1])
    assert v1 == v2

    # 3. Completing-the-square global minimum along F_phi for fixed mismatch d = F_T^* - 3*c:
    #    V(F_phi) = 2*r*|F_phi|^2 + 2*Re(d*F_phi) >= -|d|^2 / (2*r), attained at F_phi = -d^* / (2*r)
    d = (c_conj(ft_arb)[0] - 3 * c[0], c_conj(ft_arb)[1] - 3 * c[1])
    fp_min = (-c_conj(d)[0] / (2 * r), -c_conj(d)[1] / (2 * r))
    v_min = v_tree_scaled(r, fp_min, ft_arb, c)
    assert v_min == -c_norm_sq(d) / (2 * r)
    assert v1 >= v_min

    # 4. Also check |c|^2 = (3/5)^2 + (-4/5)^2 = 1 rational unit circle CP phase!
    assert c_norm_sq(c) == 1

    cert = {
        "arxiv": "2612.10254",
        "v_samples": v_samples,
        "v1": str(v1),
        "v_min": str(v_min),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
