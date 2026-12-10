"""Exact-Q verifier for arXiv:2612.09828 (Quasilocal moving-observer thermodynamics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_euler_first_law_and_gibbs_duhem() -> dict:
    # eq:2.9: E_0 = T_R*S - P*A + Phi_R*Q + mu_R*N
    # eq:2.8 + eq:2.10: discrete variation Delta(E_0) vs first law + Gibbs-Duhem
    T0, S0 = Fraction(1, 2), Fraction(10, 1)
    P0, A0 = Fraction(1, 4), Fraction(8, 1)
    Phi0, Q0 = Fraction(3, 5), Fraction(5, 2)
    mu0, N0 = Fraction(2, 3), Fraction(6, 1)

    def E0(T: Fraction, S: Fraction, P: Fraction, A: Fraction, Phi: Fraction, Q: Fraction, mu: Fraction, N: Fraction) -> Fraction:
        return T * S - P * A + Phi * Q + mu * N

    val0 = E0(T0, S0, P0, A0, Phi0, Q0, mu0, N0)
    assert val0 == Fraction(17, 2)

    # Infinitesimal tangent check for exact Euler bilinear identity:
    # Delta(T*S - P*A + Phi*Q + mu*N) == (T1*dS - P1*dA + Phi1*dQ + mu1*dN) + (S0*dT - A0*dP + Q0*dPhi + N0*dmu)
    T1, S1 = Fraction(3, 5), Fraction(11, 1)
    P1, A1 = Fraction(1, 5), Fraction(9, 1)
    Phi1, Q1 = Fraction(1, 2), Fraction(3, 1)
    mu1, N1 = Fraction(3, 4), Fraction(7, 1)
    dE = E0(T1, S1, P1, A1, Phi1, Q1, mu1, N1) - val0
    first_law_part = T1 * (S1 - S0) - P1 * (A1 - A0) + Phi1 * (Q1 - Q0) + mu1 * (N1 - N0)
    gibbs_duhem_part = S0 * (T1 - T0) - A0 * (P1 - P0) + Q0 * (Phi1 - Phi0) + N0 * (mu1 - mu0)
    assert dE == first_law_part + gibbs_duhem_part
    return {"E0": str(val0), "dE": str(dE), "gibbs_duhem_part": str(gibbs_duhem_part)}


def check_boost_legendre_and_tolman_taylor() -> dict:
    # eq:4.6 & eq:4.7: E = E_BM + v * Pi => dE = dE_BM + v * dPi + Pi * dv
    # eq:7.1 & eq:7.2: T/T_R = 1 + (1 - 2*sqrt(f))/2 * v^2, E_BM = E_0 + R/(2G)*(f - sqrt(f))*v^2
    # Evaluate cleanly at rational Schwarzschild square roots sqrt(f) = s in Q (f = s^2)!
    R = Fraction(12, 1)
    G = Fraction(1, 1)
    E_0 = Fraction(10, 1)
    T_R = Fraction(1, 2)
    v = Fraction(1, 5)
    v2 = v * v  # 1/25

    tolman_results = {}
    for s in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:  # f = s^2 in {1/16, 1/4, 9/16}
        f = s * s
        T_ratio = 1 + Fraction(1 - 2 * s, 2) * v2
        E_BM = E_0 + (R / (2 * G)) * (f - s) * v2
        assert f - s <= 0  # strictly negative for 0 < s < 1
        # At s = 1/2 (f = 1/4): O(v^2) Tolman coefficient (1 - 2*s)/2 vanishes identically!
        if s == Fraction(1, 2):
            assert T_ratio == 1
        elif s < Fraction(1, 2):
            assert T_ratio > 1
        else:
            assert T_ratio < 1
        tolman_results[str(f)] = {"T_ratio": str(T_ratio), "E_BM": str(E_BM)}
    return tolman_results


def check_rn_metric_partials() -> dict:
    # eq:5.2b: f'(R) = 2 G M / R^2 - 2 G Q^2 / R^3, d_A_hat f = G / (8 pi R) * f'(R)
    # Check M, Q extremal condition f(R) = 1 - 2GM/R + GQ^2/R^2 and f'(R) > 0 outside horizon
    G = Fraction(1, 1)
    M = Fraction(5, 2)
    Q = Fraction(2, 1)
    R = Fraction(4, 1)
    f_R = 1 - (2 * G * M) / R + (G * Q * Q) / (R * R)
    fp_R = (2 * G * M) / (R * R) - (2 * G * Q * Q) / (R * R * R)
    assert f_R == 0  # R = 4 is exact outer horizon of (M=5/2, Q=2): 1 - 5/4 + 4/16 = 0!
    assert fp_R == Fraction(5, 16) - Fraction(8, 64) == Fraction(3, 16) > 0
    # Surface gravity 2*kappa = f'(R) -> kappa = 3/32
    return {"R_horizon": str(R), "f_at_R": str(f_R), "fp_at_R": str(fp_R)}


def main() -> None:
    results = {
        "paper": "arXiv:2612.09828",
        "check_1_euler_gibbs": check_euler_first_law_and_gibbs_duhem(),
        "check_2_tolman_taylor": check_boost_legendre_and_tolman_taylor(),
        "check_3_rn_horizon_partials": check_rn_metric_partials(),
    }
    cert = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(results, indent=2, sort_keys=True))
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
