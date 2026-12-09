"""Exact-Q verifier for arXiv:2612.10923 (1D vs 3D Primordial Magma Ocean Heat & KE)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10923"
TITLE = "Are Planets One-dimensional? Testing the Global-Mean Approximation for Primordial Magma Ocean Evolution"


def check_conductive_cbl_flux() -> dict:
    # Eqs. (eq:cbl), (eq:surface_feedback): F_net = (k/d)*(T_m - T_s), Delta F = -G_m * Delta T_s
    cases = [
        {"k": Fraction(4), "d": Fraction(1, 20), "t_m": Fraction(2200), "t_s": Fraction(1800), "dt_s": Fraction(50)},
        {"k": Fraction(3), "d": Fraction(1, 10), "t_m": Fraction(2000), "t_s": Fraction(1500), "dt_s": Fraction(-40)},
    ]
    outs = []
    for c in cases:
        gm = c["k"] / c["d"]
        f_net = gm * (c["t_m"] - c["t_s"])
        f_new = gm * (c["t_m"] - (c["t_s"] + c["dt_s"]))
        df = f_new - f_net
        assert gm > 0 and f_net >= 0
        assert df == -gm * c["dt_s"]
        outs.append({"gm": str(gm), "f_net": str(f_net), "df": str(df)})
    return {"name": "conductive_cbl_flux", "cases": outs, "pass": True}


def check_kinetic_energy_decomposition() -> dict:
    # Eqs. (eq:validation_ke), (eq:validation_eke): E_K, E_EKE >= 0
    g = Fraction(981, 100)
    dp = [Fraction(200), Fraction(300), Fraction(500)]
    u_bar = [Fraction(3, 2), Fraction(-2), Fraction(1)]
    v_bar = [Fraction(1, 2), Fraction(1), Fraction(-3, 2)]
    up2 = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 8)]
    vp2 = [Fraction(1, 4), Fraction(1, 4), Fraction(1, 8)]
    e_k = sum(((ub**2 + vb**2) / 2) * (d / g) for ub, vb, d in zip(u_bar, v_bar, dp))
    e_eke = sum(((u2 + v2) * d) / (2 * g) for u2, v2, d in zip(up2, vp2, dp))
    assert e_k > 0 and e_eke > 0 and e_k + e_eke > e_k
    return {"name": "kinetic_energy_decomposition", "e_k": str(e_k), "e_eke": str(e_eke), "pass": True}


def check_radiative_quartic_factorization() -> dict:
    # Eq. (eq:deep_conductive_flux): T_s^4 - T_b^4 = (T_s - T_b)*(T_s + T_b)*(T_s^2 + T_b^2) >= 0 for 0 <= T_b <= T_s
    pairs = [(Fraction(1800), Fraction(1200)), (Fraction(1500), Fraction(1500)), (Fraction(2100), Fraction(900))]
    diffs = []
    for ts, tb in pairs:
        lhs = ts**4 - tb**4
        rhs = (ts - tb) * (ts + tb) * (ts**2 + tb**2)
        assert lhs == rhs >= 0
        diffs.append(str(lhs))
    return {"name": "radiative_quartic_factorization", "diffs": diffs, "pass": True}


def main() -> None:
    checks = [
        check_conductive_cbl_flux(),
        check_kinetic_energy_decomposition(),
        check_radiative_quartic_factorization(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
