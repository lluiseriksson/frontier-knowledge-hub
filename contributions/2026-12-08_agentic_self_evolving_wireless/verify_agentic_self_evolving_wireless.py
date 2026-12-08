#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.09751:
Beyond Generations: Toward Self-Evolving Agentic Wireless Networks.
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
    # 1. Generational forecast gap (Introduction): 2017 GSMA forecast 1.1B 5G connections vs >2.7B actual in 2025
    proj_2025 = Fraction("1.1")
    actual_2025 = Fraction("2.7")
    check(
        "5g_forecast_underprediction_ratio",
        actual_2025 > Fraction(2) * proj_2025
        and actual_2025 / proj_2025 == Fraction(27, 11),
    )

    # 2. Case Study A: Point2Radio Wireless World Model on UrbanRadio3D (Table tab:urban-pl)
    # Format: (obs%, method): (RMSE, NMSE, SSIM)
    p2r_table = {
        ("0%",  "RadioDiff-3D"): (Fraction("0.1325"), Fraction("0.3472"), Fraction("0.6453")),
        ("0%",  "Point2Radio"):  (Fraction("0.0496"), Fraction("0.0225"), Fraction("0.8743")),
        ("10%", "RadioDiff-3D"): (Fraction("0.0481"), Fraction("0.0550"), Fraction("0.8187")),
        ("10%", "Point2Radio"):  (Fraction("0.0419"), Fraction("0.0156"), Fraction("0.9144")),
    }
    for obs in ("0%", "10%"):
        rd = p2r_table[(obs, "RadioDiff-3D")]
        p2 = p2r_table[(obs, "Point2Radio")]
        check(f"p2r_beats_radiodiff_{obs}", p2[0] < rd[0] and p2[1] < rd[1] and p2[2] > rd[2])
    # NMSE reduction factors: 0% > 15x improvement, 10% > 3.5x improvement, plus 0% -> 10% sparse adaptation improves P2R!
    check(
        "p2r_nmse_reduction_and_adaptation",
        p2r_table[("0%", "RadioDiff-3D")][1] > Fraction(15) * p2r_table[("0%", "Point2Radio")][1]
        and p2r_table[("10%", "RadioDiff-3D")][1] > Fraction("3.5") * p2r_table[("10%", "Point2Radio")][1]
        and p2r_table[("10%", "Point2Radio")][0] < p2r_table[("0%", "Point2Radio")][0]
        and p2r_table[("10%", "Point2Radio")][1] < p2r_table[("0%", "Point2Radio")][1]
        and p2r_table[("10%", "Point2Radio")][2] > p2r_table[("0%", "Point2Radio")][2],
    )

    # 3. Case Study B: SiteEvo Autonomous Wireless MIMO Detector Discovery (Table tab:siteevo-results)
    # Sites A, B, C @ 3dB, 200-symbol block: (BER x10^-4, FLOPs x10^9)
    siteevo = {
        "A": {"OAMP-Net": (Fraction("64.12"), Fraction("2.59")), "StageI": (Fraction("3.49"), Fraction("1.15")), "StageII": (Fraction("3.69"), Fraction("0.95"))},
        "B": {"OAMP-Net": (Fraction("2.89"),  Fraction("1.96")), "StageI": (Fraction("1.14"), Fraction("1.12")), "StageII": (Fraction("0.95"), Fraction("0.81"))},
        "C": {"OAMP-Net": (Fraction("1.50"),  Fraction("2.59")), "StageI": (Fraction("0.34"), Fraction("1.87")), "StageII": (Fraction("0.34"), Fraction("1.23"))},
    }
    for site, rows in siteevo.items():
        oa, s1, s2 = rows["OAMP-Net"], rows["StageI"], rows["StageII"]
        check(
            f"siteevo_stage_dominance_{site}",
            s1[0] < oa[0] and s2[0] < oa[0]
            and s2[1] < s1[1] < oa[1],
        )
    # Site A Stage I cuts BER by >18x; Stage II FLOPs cut vs OAMP-Net >= 2x across all 3 sites!
    check(
        "siteevo_ber_and_2x_flop_reductions",
        siteevo["A"]["OAMP-Net"][0] > Fraction(18) * siteevo["A"]["StageI"][0]
        and all(rows["OAMP-Net"][1] > Fraction(2) * rows["StageII"][1] for rows in siteevo.values()),
    )

    # 4. Case Study C: WirelessAgent++ MCTS Workflow Evolution on WirelessBench (Table tab:wa-trajectory)
    # (Task: (Seed, AfterTools, Best, SearchCostUSD))
    wa_table = {
        "Homework":  (Fraction("62.44"), Fraction("80.86"), Fraction("81.78"), Fraction("4.95")),
        "Slicing":   (Fraction("61.30"), Fraction("90.50"), Fraction("92.18"), Fraction("0.99")),
        "Assurance": (Fraction("65.76"), Fraction("93.59"), Fraction("96.89"), Fraction("1.05")),
    }
    for task, (seed, tools, best, cost) in wa_table.items():
        check(
            f"wa_monotone_evolution_{task}",
            seed < tools < best
            and (tools - seed) > (best - tools)  # largest gain comes from domain tool introduction!
            and cost < Fraction(5),              # all search costs < $5 per task
        )
    # Verify exact gains: Homework +19.34%, Slicing +30.88%, Assurance +31.13%
    check(
        "wa_total_gains_exact",
        wa_table["Homework"][2] - wa_table["Homework"][0] == Fraction("19.34")
        and wa_table["Slicing"][2] - wa_table["Slicing"][0] == Fraction("30.88")
        and wa_table["Assurance"][2] - wa_table["Assurance"][0] == Fraction("31.13"),
    )

    summary = {
        "arxiv": "2612.09751",
        "title": "Beyond Generations: Toward Self-Evolving Agentic Wireless Networks",
        "checks_passed": len(checks),
        "checks_total": len(checks),
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(summary, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={len(checks)}/{len(checks)}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
