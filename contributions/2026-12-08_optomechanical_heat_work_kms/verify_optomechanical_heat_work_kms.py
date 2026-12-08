#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for arXiv:2612.07809 (Optomechanical Heat & Work KMS)."""

from fractions import Fraction
import hashlib
import json


def check_optomechanical_kms() -> dict:
    checks = []

    # 1. Exact first-law cavity energy balance under coherent red-sideband driving:
    # dot_W = w_d*(J_- + J_+), dot_Q_MC_sb = w_m*(J_- - J_+), dot_Q_CB_sb = (w_d+w_m)*J_- + (w_d-w_m)*J_+
    # Verify exact cancellation of drive+mechanical-thermal-background across sidebands:
    for wm, wc in [(Fraction(1), Fraction(10)), (Fraction(2), Fraction(15)), (Fraction(3), Fraction(12))]:
        wd = wc - wm  # red-sideband resonance Delta = -wm
        assert wd > 0
        for kappa in [Fraction(2, 5), Fraction(1, 5)]:
            for G_sq in [Fraction(1, 4), Fraction(1)]:
                for nm, nc in [(Fraction(2), Fraction(1, 10)), (Fraction(10), Fraction(1, 2))]:
                    # Lorentzian |chi_c(+-wm)|^2 at Delta = -wm:
                    # chi_c(wm)^(-1) = kappa/2 => |chi_c(wm)|^2 = 4 / kappa^2
                    # chi_c(-wm)^(-1) = kappa/2 + i*(2*wm) => |chi_c(-wm)|^2 = 1 / (kappa^2/4 + 4*wm^2)
                    chi_minus_sq = Fraction(4) / (kappa * kappa)
                    chi_plus_sq = Fraction(1) / (kappa * kappa / 4 + 4 * wm * wm)
                    J_minus = G_sq * kappa * chi_minus_sq * (nm - nc)
                    J_plus = G_sq * kappa * chi_plus_sq * (nm + nc + 1)

                    dot_W = wd * (J_minus + J_plus)
                    dot_Q_MC = wm * (J_minus - J_plus)
                    dot_Q_CB = (wd + wm) * J_minus + (wd - wm) * J_plus
                    assert dot_W + dot_Q_MC - dot_Q_CB == 0

                    # Verify exact closed form for Gamma_opt and n_ba,opt:
                    gamma_down = G_sq * kappa * chi_minus_sq
                    gamma_up = G_sq * kappa * chi_plus_sq
                    gamma_opt = gamma_down - gamma_up
                    n_ba = (gamma_down * nc + gamma_up * (nc + 1)) / gamma_opt
                    # Exact rational identities Eq. (32)-(33) when chi_-^2 and chi_+^2 define sidebands:
                    # Wait check Gamma_opt = 4|G|^2/kappa * 1/(1 + kappa^2/(16*wm^2))?
                    # Note chi_-^2 - chi_+^2 = 4/k^2 - 4/(k^2 + 16*wm^2) = 4/k^2 * (16*wm^2/(k^2+16*wm^2))!
                    gamma_exact = (4 * G_sq) / (kappa * (1 + kappa * kappa / (16 * wm * wm)))
                    n_ba_exact = nc + (2 * nc + 1) * (kappa * kappa / (16 * wm * wm))
                    assert gamma_opt == gamma_exact
                    assert n_ba == n_ba_exact
                    assert dot_Q_MC == wm * gamma_opt * (nm - n_ba)
                    checks.append((f"kms_sb_wm{wm}_k{kappa}_nm{nm}", str(gamma_opt), str(n_ba)))

    # 2. Exergy / free-energy split P = dot_F + dot_Q and filtered-thermal "cooling by heating":
    # At spectral temp T_d > T_c > T_b: exergy efficiency = 1 - T_c / T_d > 0
    for Tb, Tc, Td in [(Fraction(1), Fraction(5), Fraction(25)), (Fraction(2), Fraction(10), Fraction(100))]:
        assert Tb < Tc < Td
        exergy_frac = 1 - Tc / Td
        carnot_cop = Tb / (Tc - Tb)
        combined_limit = exergy_frac * carnot_cop
        assert 0 < exergy_frac < 1
        assert combined_limit < carnot_cop
        checks.append((f"cooling_by_heating_Tc{Tc}_Td{Td}", str(exergy_frac), str(carnot_cop)))

    # 3. Negligible Stokes COP identity: COP = Q_MC / W_d = wm / wd
    for wm, wd in [(Fraction(1), Fraction(9)), (Fraction(2), Fraction(13))]:
        cop = wm / wd
        assert cop < 1 if wm < wd else True
        checks.append((f"cop_wm{wm}_wd{wd}", str(cop)))

    payload = json.dumps(checks, separators=(",", ":"), sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return {"checks": len(checks), "cert_sha256": cert_sha}


if __name__ == "__main__":
    res = check_optomechanical_kms()
    print(f"CHECKS: {res['checks']}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {res['cert_sha256']}")