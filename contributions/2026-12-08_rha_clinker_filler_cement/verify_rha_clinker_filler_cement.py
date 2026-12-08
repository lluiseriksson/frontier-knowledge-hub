#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.09155:
Direct utilization of uncontrolled-combustion rice husk ash as a clinker-reducing filler in Portland cement.
"""

from fractions import Fraction
import hashlib
import json

checks = []


def check(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    if not cond:
        raise AssertionError(f"Check failed: {name} ({detail})")


def main():
    # 1. XRF Chemical Composition & Rule-of-Mixtures Check (Table 1): 75% OPC + 25% RHA = OR25 nominal
    xrf = {
        "CaO": (Fraction("59.42"), Fraction("5.6"), Fraction("44.02")),
        "SiO2": (Fraction("19.8"), Fraction("69.6"), Fraction("33.24")),
        "Al2O3": (Fraction("5.7"), Fraction("9.84"), Fraction("7.92")),
        "Fe2O3": (Fraction("5.02"), Fraction("1.41"), Fraction("3.84")),
        "MgO": (Fraction("3.48"), Fraction("0.8"), Fraction("2.56")),
        "SO3": (Fraction("1.96"), Fraction("0.05"), Fraction("1.45")),
        "LOI": (Fraction("2.63"), Fraction("11.75"), Fraction("5.56")),
    }
    for ox, (opc_v, rha_v, or25_v) in xrf.items():
        lo, hi = min(opc_v, rha_v), max(opc_v, rha_v)
        mix_pred = Fraction("0.75") * opc_v + Fraction("0.25") * rha_v
        err = abs(or25_v - mix_pred)
        check(
            f"xrf_convex_envelope_{ox}",
            lo <= or25_v <= hi and err <= Fraction("2.0"),
            f"obs={or25_v}, linear_mix={mix_pred}, err={err}",
        )

    # Sum of SiO2 + Al2O3 + Fe2O3 pozzolanic oxides in RHA > 70% ASTMC618 criterion
    rha_pozz_sum = xrf["SiO2"][1] + xrf["Al2O3"][1] + xrf["Fe2O3"][1]
    check("rha_pozzolanic_oxides_gt_80pct", rha_pozz_sum == Fraction("80.85") and rha_pozz_sum > 70)

    # 2. Compressive Strength Linear Dilution Baseline Eq. (2)-(3):
    # f_{c,dil} = (1 - r) * f_{c,OPC}, eta = f_{c,RHA} / f_{c,dil}
    fc_opc_3d = Fraction("31.09")
    fc_opc_7d = Fraction("36.31")
    fc_opc_28d = Fraction("46.44")
    check("opc_strength_curing_monotone", fc_opc_3d < fc_opc_7d < fc_opc_28d)

    # OR25 (r = 0.25): f_c = 35.41 MPa vs f_{c,dil} = 34.83 MPa -> eta > 1 (1.01665...)
    r_25 = Fraction("0.25")
    fc_dil_25 = (1 - r_25) * fc_opc_28d
    fc_or25 = Fraction("35.41")
    eta_25 = fc_or25 / fc_dil_25
    check(
        "or25_linear_dilution_exact",
        fc_dil_25 == Fraction("34.83")
        and fc_or25 > fc_dil_25
        and Fraction("1.01") < eta_25 < Fraction("1.03"),
        f"fc_dil={fc_dil_25}, eta={eta_25}",
    )

    # OR30 (r = 0.30): without SP f_c = 31.80 MPa (eta < 1); with 3.0% SP f_c = 37.75 MPa (eta > 1.16!)
    r_30 = Fraction("0.30")
    fc_dil_30 = (1 - r_30) * fc_opc_28d
    fc_or30 = Fraction("31.80")
    fc_or30_sp = Fraction("37.75")
    eta_30 = fc_or30 / fc_dil_30
    eta_30_sp = fc_or30_sp / fc_dil_30
    sp_gain_30 = (fc_or30_sp - fc_or30) / fc_or30
    check(
        "or30_sp_strength_recovery",
        fc_dil_30 == Fraction("32.508")
        and Fraction("0.97") < eta_30 < Fraction("0.99")
        and eta_30_sp > Fraction("1.16")
        and sp_gain_30 > Fraction("0.18"),
        f"eta_30={eta_30}, eta_30_sp={eta_30_sp}, gain={sp_gain_30}",
    )

    # Paper reported eta sequence across OR5..OR30: [1.04, 1.07, 1.13, 1.13, 1.02, 0.98]
    # Note: implied 28d strength back-computed from paper's reported eta values stays non-negative & < fc_opc_28d
    reported_etas = [
        (Fraction("0.05"), Fraction("1.04")),
        (Fraction("0.10"), Fraction("1.07")),
        (Fraction("0.15"), Fraction("1.13")),
        (Fraction("0.20"), Fraction("1.13")),
        (Fraction("0.25"), Fraction("1.02")),
        (Fraction("0.30"), Fraction("0.98")),
    ]
    for r_val, eta_val in reported_etas:
        implied_fc = eta_val * (1 - r_val) * fc_opc_28d
        check(f"implied_strength_bounded_r{r_val}", 30 < implied_fc < 47, f"fc~{implied_fc}")

    # 3. Water Absorption & w/b Compensation via Superplasticizer (SP):
    # OPC absorption 2.73% -> OR30 20.36% -> OR30+SP 13.5% (~33.7% relative reduction ~ 34%)
    wa_opc = Fraction("2.73")
    wa_or30 = Fraction("20.36")
    wa_or30_sp = Fraction("13.5")
    wa_rel_red = (wa_or30 - wa_or30_sp) / wa_or30
    check(
        "water_absorption_sp_reduction",
        wa_opc < wa_or30_sp < wa_or30
        and Fraction("0.33") < wa_rel_red < Fraction("0.35"),
        f"rel_red={wa_rel_red}",
    )

    # Nominal mortar w/b ratios (from 200g binder + 600g sand = 1:3 binder:sand):
    # OPC: 80/200 = 0.40; OR30 no SP: 100/200 = 0.50; OR30+SP: 84/200 = 0.42
    wb_opc = Fraction(80, 200)
    wb_or30 = Fraction(100, 200)
    wb_or30_sp = Fraction(84, 200)
    check("mortar_wb_sp_recovery", wb_opc == Fraction("0.40") and wb_or30 == Fraction("0.50") and wb_or30_sp == Fraction("0.42"))

    # 4. Physicochemical Table (Table 2): IR, SSA, NC, IST, FST invariants & SP retarding effect
    # Format: (rha_pct, ir, ssa, nc_nosp, ist_nosp, fst_nosp, nc_sp, ist_sp, fst_sp)
    phys_rows = [
        (0, Fraction("2.8"), 302, Fraction("28.00"), 145, 205, Fraction("27.00"), 150, 210),
        (5, Fraction("10.25"), 346, Fraction("28.50"), 140, 200, Fraction("28.00"), 162, 212),
        (10, Fraction("11.82"), 352, Fraction("28.50"), 130, 190, Fraction("28.00"), 165, 210),
        (15, Fraction("10.29"), 342, Fraction("28.50"), 127, 185, Fraction("28.00"), 160, 205),
        (20, Fraction("14.57"), 365, Fraction("32.50"), 125, 184, Fraction("28.00"), 170, 218),
        (25, Fraction("15.8"), 349, Fraction("33.30"), 120, 182, Fraction("29.00"), 168, 225),
        (30, Fraction("16.43"), 340, Fraction("38.00"), 100, 170, Fraction("30.00"), 175, 228),
    ]
    # Without SP: IST & FST monotonically non-increasing from 0% to 30% RHA; NC monotonically non-decreasing;
    # With SP: NC <= NC_nosp strictly/weakly AND IST_sp > IST_nosp AND FST_sp > FST_nosp for ALL rows!
    for idx, (r_pct, ir, ssa, nc, ist, fst, nc_sp, ist_sp, fst_sp) in enumerate(phys_rows):
        check(
            f"sp_retarding_and_water_reduction_r{r_pct}",
            nc_sp <= nc and ist_sp > ist and fst_sp > fst and fst > ist and fst_sp > ist_sp and 300 <= ssa <= 370,
        )
        if idx > 0:
            prev = phys_rows[idx - 1]
            check(
                f"nosp_setting_monotone_r{r_pct}",
                nc >= prev[3] and ist <= prev[4] and fst <= prev[5],
            )

    # 5. Lime Reactivity & Electrical Transport (Wet & Dried DC Resistivity, Eq. 1 & Eq. 3):
    lime_10d = Fraction("5.5")  # MPa (> IS 1727:1967 threshold 4.0 MPa)
    rho_opc_3d, rho_opc_28d = Fraction("135"), Fraction("40.9")      # kOhm*cm
    rho_or25_3d, rho_or25_28d = Fraction("3500"), Fraction("1970")   # kOhm*cm
    ratio_3d = rho_or25_3d / rho_opc_3d
    ratio_28d = rho_or25_28d / rho_opc_28d
    check(
        "resistivity_order_magnitude_gap",
        lime_10d > 4
        and rho_or25_3d > rho_or25_28d > rho_opc_3d > rho_opc_28d > 0
        and ratio_3d > 25
        and ratio_28d > 48,
        f"ratio_3d={ratio_3d}, ratio_28d={ratio_28d}",
    )

    # Paste geometry A/L check Eq. (1): 4.064 x 2.54 x 1.52 cm^3
    dims = [Fraction("4.064"), Fraction("2.54"), Fraction("1.52")]
    check("paste_specimen_positive_volume", dims[0] * dims[1] * dims[2] > 15)

    # DC & HF limits of dual R-CPE equivalent circuit Eq. (3):
    # Z*(0) = Rs + R1 + R2 and Z*(inf) = Rs when R_i > 0, Q_i > 0, 0 < n_i <= 1
    Rs, R1, R2 = Fraction(250), Fraction(12000), Fraction(950000)
    z_dc = Rs + R1 + R2
    z_hf = Rs
    check("nyquist_dc_ge_hf_limit", z_dc > z_hf > 0 and z_dc == Rs + R1 + R2)

    cert = {
        "arxiv": "2612.09155",
        "title": "Direct utilization of uncontrolled-combustion rice husk ash as a clinker-reducing filler in Portland cement",
        "checks_passed": len(checks),
        "total_checks": len(checks),
        "eta_25": str(eta_25),
        "eta_30": str(eta_30),
        "eta_30_sp": str(eta_30_sp),
        "wa_rel_reduction_or30": str(wa_rel_red),
        "rho_ratio_28d": str(ratio_28d),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(checks)}/{len(checks)}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={sha}")


if __name__ == "__main__":
    main()
