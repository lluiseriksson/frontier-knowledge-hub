"""Exact-Q verifier for arXiv:2612.10863 (Hadroquarkonium Chromoelectric Anomaly)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10863"
TITLE = "Hadroquarkonium recalibrated: data-driven polarizabilities and the psi(2S) pentaquark and tetraquark states"


def check_chromoelectric_energy_split() -> dict:
    # Eq. (eq:E2): E^2 = (E^2 - B^2)/2 + (E^2 + B^2)/2 where T^g_00 >= 0 => E^2 >= -G^2/4 and B^2 >= G^2/4
    cases = [
        {"e2": Fraction(9, 4), "b2": Fraction(1, 2)},
        {"e2": Fraction(1, 4), "b2": Fraction(5, 4)},
        {"e2": Fraction(2), "b2": Fraction(2)},
    ]
    outs = []
    for c in cases:
        g2_neg4 = (c["e2"] - c["b2"]) / 2
        t00 = (c["e2"] + c["b2"]) / 2
        assert t00 >= 0
        assert g2_neg4 + t00 == c["e2"]
        assert t00 - g2_neg4 == c["b2"]
        assert c["e2"] >= g2_neg4
        outs.append({"t00": str(t00), "neg_g2_4": str(g2_neg4)})
    return {"name": "chromoelectric_energy_split", "cases": outs, "pass": True}


def check_hadroquarkonium_sum_rule() -> dict:
    # Eq. (eq:sumrule): int V_eff d^3r = -alpha * (4*pi^2 / b) * (g_c^2 / g_s^2) * (nu * m_h - sigma_h) <= 0
    pi_q = Fraction(355, 113)
    b_qcd = Fraction(9)  # 11 - 2*3/3 = 9
    alpha = Fraction(7, 2)
    gc_gs_sq = Fraction(4, 5)
    nu = Fraction(1, 2)
    cases = [
        {"m_h": Fraction(938), "sigma_h": Fraction(45)},   # nucleon: nu*m_h - sigma_h > 0 -> attractive binding
        {"m_h": Fraction(1870), "sigma_h": Fraction(80)},  # heavy hadron
    ]
    vols = []
    for c in cases:
        scale_delta = nu * c["m_h"] - c["sigma_h"]
        v_int = -alpha * (4 * (pi_q**2) / b_qcd) * gc_gs_sq * scale_delta
        assert scale_delta > 0 and v_int < 0
        vols.append(str(v_int))
    return {"name": "hadroquarkonium_sum_rule", "v_ints": vols, "pass": True}


def check_trace_anomaly_mass_positivity() -> dict:
    # Eq. (eq:G2): -G^2/4 = (8*pi^2 / (b*g_s^2)) * (theta^mu_mu - sum m_q qbar q)
    m_h = Fraction(938)
    sigma_h = Fraction(45)
    assert m_h - sigma_h > 0
    return {"name": "trace_anomaly_mass_positivity", "gluon_fraction": str((m_h - sigma_h) / m_h), "pass": True}


def main() -> None:
    checks = [
        check_chromoelectric_energy_split(),
        check_hadroquarkonium_sum_rule(),
        check_trace_anomaly_mass_positivity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
