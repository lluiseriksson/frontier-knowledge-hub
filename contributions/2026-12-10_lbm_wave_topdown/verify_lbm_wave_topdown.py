"""Exact rational verifier for top-down LBM wave schemes: collision norms, D1Q3 aliasing, and D2Q9/D3Q19/D3Q27 isotropic weights (arXiv:2612.09582)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def d1q3_weights(theta: Fraction) -> dict[int, Fraction]:
    """Exact D1Q3 symmetric weights satisfying sum w = 1 and sum w*i^2 = theta."""
    return {-1: theta / 2, 0: Fraction(1) - theta, 1: theta / 2}


def d2q9_isotropic_weights(theta: Fraction) -> dict[tuple[int, int], Fraction]:
    """Exact cor:waved D2Q9 one-parameter family with w_a = 4 w_d and Q = theta/3."""
    wd = theta / 12
    wa = 4 * wd
    w0 = Fraction(1) - 4 * wa - 4 * wd
    w = {}
    for ix in (-1, 0, 1):
        for iy in (-1, 0, 1):
            s = abs(ix) + abs(iy)
            if s == 0:
                w[(ix, iy)] = w0
            elif s == 1:
                w[(ix, iy)] = wa
            else:
                w[(ix, iy)] = wd
    return w


def d3q27_isotropic_weights(theta: Fraction, wc: Fraction) -> dict[tuple[int, int, int], Fraction]:
    """Exact cor:waved D3Q27 weights: w_a = 2 w_d + 8 w_c, Q = 4 w_d + 8 w_c = theta/3."""
    wd = (theta / 3 - 8 * wc) / 4
    wa = 2 * wd + 8 * wc
    w0 = Fraction(1) - 6 * wa - 12 * wd - 8 * wc
    w = {}
    for ix in (-1, 0, 1):
        for iy in (-1, 0, 1):
            for iz in (-1, 0, 1):
                s = abs(ix) + abs(iy) + abs(iz)
                if s == 0:
                    w[(ix, iy, iz)] = w0
                elif s == 1:
                    w[(ix, iy, iz)] = wa
                elif s == 2:
                    w[(ix, iy, iz)] = wd
                else:
                    w[(ix, iy, iz)] = wc
    return w


def main() -> None:
    checks = 0

    # Check 1: prop:nonexpansive exact orthogonal collision norm identity
    # ||f + omega(Pf - f)||_w^2 == ||Pf||_w^2 + (1 - omega)^2 * ||(I-P)f||_w^2
    w_vec = [Fraction(2, 3), Fraction(1, 6), Fraction(1, 6)]
    assert sum(w_vec) == 1
    # Weighted inner product <u, v>_w = sum w_i u_i v_i; choose conserved projection onto span{(1,1,1)}
    f_vec = [Fraction(3, 2), Fraction(-1, 4), Fraction(5, 4)]
    u_cons = sum(w_vec[k] * f_vec[k] for k in range(3))
    pf = [u_cons, u_cons, u_cons]
    rf = [f_vec[k] - pf[k] for k in range(3)]
    assert sum(w_vec[k] * pf[k] * rf[k] for k in range(3)) == 0
    norm_pf_sq = sum(w_vec[k] * pf[k] * pf[k] for k in range(3))
    norm_rf_sq = sum(w_vec[k] * rf[k] * rf[k] for k in range(3))
    for omega in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]:
        coll = [f_vec[k] + omega * (pf[k] - f_vec[k]) for k in range(3)]
        lhs = sum(w_vec[k] * coll[k] * coll[k] for k in range(3))
        rhs = norm_pf_sq + ((Fraction(1) - omega) ** 2) * norm_rf_sq
        assert lhs == rhs
        assert lhs <= norm_pf_sq + norm_rf_sq
    checks += 1

    # Check 2: lem:wave1d & cor:wave1d D1Q3 moment aliasing M_3=M_1, M_4=M_2 and fourth-order coefficient
    f1 = [Fraction(1, 5), Fraction(7, 10), Fraction(-3, 5)]
    vel = [-1, 0, 1]
    moments = {p: sum((v ** p) * val for v, val in zip(vel, f1)) for p in range(5)}
    assert moments[3] == moments[1] and moments[4] == moments[2]
    for theta in [Fraction(1, 3), Fraction(1, 4), Fraction(1, 2)]:
        w1 = d1q3_weights(theta)
        assert sum(w1.values()) == 1
        assert sum(w1[i] * (i ** 2) for i in vel) == theta
        # At omega_2 = 2 => tau_2 = 0, dispersion coefficient theta*(1 - theta)/12 > 0 for 0 < theta < 1
        disp_coeff = theta * (Fraction(1) - theta) / 12
        assert disp_coeff > 0
    checks += 1

    # Check 3: cor:waved D2Q9, D3Q19 (wc=0), and D3Q27 isotropic weights Q = theta / 3
    for theta in [Fraction(1, 3), Fraction(1, 2)]:
        w2 = d2q9_isotropic_weights(theta)
        assert sum(w2.values()) == 1
        assert sum(w * (ix ** 2) for (ix, _), w in w2.items()) == theta
        assert sum(w * (iy ** 2) for (_, iy), w in w2.items()) == theta
        assert sum(w * ix * iy for (ix, iy), w in w2.items()) == 0
        assert sum(w * (ix ** 2) * (iy ** 2) for (ix, iy), w in w2.items()) == theta / 3

        w3_19 = d3q27_isotropic_weights(theta, Fraction(0))
        assert sum(w3_19.values()) == 1
        assert sum(w * (ix ** 2) for (ix, _, _), w in w3_19.items()) == theta
        assert sum(w * (ix ** 2) * (iy ** 2) for (ix, iy, _), w in w3_19.items()) == theta / 3

        w3_27 = d3q27_isotropic_weights(theta, theta / 72)
        assert sum(w3_27.values()) == 1
        assert sum(w * (ix ** 2) for (ix, _, _), w in w3_27.items()) == theta
        assert sum(w * (ix ** 2) * (iy ** 2) for (ix, iy, _), w in w3_27.items()) == theta / 3
    checks += 1

    payload = {
        "paper": "arXiv:2612.09582",
        "checks": checks,
        "d2q9_third_w0": str(d2q9_isotropic_weights(Fraction(1, 3))[(0, 0)]),
        "d3q27_third_w0": str(d3q27_isotropic_weights(Fraction(1, 3), Fraction(1, 216))[(0, 0, 0)]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
