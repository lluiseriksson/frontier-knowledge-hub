"""Exact rational verifier for metric graph TFWE critical regularity & elliptic splits (arXiv:2612.09807)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def critical_sobolev_exponent(alpha: Fraction) -> Fraction:
    """Critical trace regularity s_alpha = (2 - alpha) / 4 for 1 < alpha < 2 (eq:intro-critical)."""
    return (Fraction(2) - alpha) / Fraction(4)


def graph_trace_constant(edge_lengths: list[Fraction]) -> Fraction:
    """Graph vertex-trace constant C_Gamma = 2 + max_i ell_i^-1 (eq:vertex-spectral-mass)."""
    return Fraction(2) + max(Fraction(1) / l_i for l_i in edge_lengths)


def symmetric_drift_split(a: Fraction, b: Fraction, d: Fraction, c: Fraction, kappa: Fraction,
                          yx: Fraction, vx: Fraction, y: Fraction, v: Fraction) -> tuple[Fraction, Fraction]:
    """Verify exact bilinear form decomposition B_t = s_t + L_t."""
    bt = a * yx * vx + b * yx * v + d * y * vx + c * y * v
    st = a * yx * vx + d * (y * vx + yx * v) + kappa * y * v
    lt = (b - d) * yx * v + (c - kappa) * y * v
    return bt, st + lt


def main() -> None:
    checks = 0

    # Check 1: Critical regularity s_alpha = (2 - alpha) / 4 range and strict antitonicity on (1, 2)
    alphas = [Fraction(6, 5), Fraction(4, 3), Fraction(3, 2), Fraction(7, 4), Fraction(15, 8)]
    exps = [critical_sobolev_exponent(a) for a in alphas]
    assert exps == [Fraction(1, 5), Fraction(1, 6), Fraction(1, 8), Fraction(1, 16), Fraction(1, 32)]
    assert all(Fraction(0) < s < Fraction(1, 4) for s in exps)
    assert all(exps[i] > exps[i + 1] for i in range(len(exps) - 1))
    assert all(Fraction(4) * s + a == Fraction(2) for s, a in zip(exps, alphas))
    checks += 1

    # Check 2: Symmetric principal part + drift-potential remainder decomposition B_t = s_t + L_t
    bt, split_val = symmetric_drift_split(
        a=Fraction(3, 2),
        b=Fraction(2, 5),
        d=Fraction(-1, 3),
        c=Fraction(5, 7),
        kappa=Fraction(1),
        yx=Fraction(4, 3),
        vx=Fraction(-3, 5),
        y=Fraction(7, 4),
        v=Fraction(2, 9),
    )
    assert bt == split_val
    # Graph trace constant on finite metric graph edges
    c_gam = graph_trace_constant([Fraction(1, 2), Fraction(3, 4), Fraction(2, 1)])
    assert c_gam == Fraction(4)
    checks += 1

    # Check 3: Time-reversal involution R_T f(t) = f(T - t) & critical vs super-critical regularity gap
    t_horizon = Fraction(10)
    t = Fraction(7, 3)
    assert t_horizon - (t_horizon - t) == t
    # Conservation identity 4 * (s_alpha_1 - s_alpha_2) = alpha_2 - alpha_1
    a1, a2 = Fraction(4, 3), Fraction(5, 3)
    assert Fraction(4) * (critical_sobolev_exponent(a1) - critical_sobolev_exponent(a2)) == a2 - a1
    checks += 1

    payload = {
        "paper": "arXiv:2612.09807",
        "checks": checks,
        "s_3_2": str(critical_sobolev_exponent(Fraction(3, 2))),
        "c_gam": str(c_gam),
        "bt": str(bt),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
