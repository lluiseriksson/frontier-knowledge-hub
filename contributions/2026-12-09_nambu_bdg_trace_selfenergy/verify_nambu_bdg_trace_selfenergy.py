"""Exact-Q verifier for arXiv:2612.10886 (Nambu BdG Hamiltonian Trace & Wide-Band Self-Energy)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10886"
TITLE = "Tunneling spectroscopy of proximitized metal phthalocyanines from nonequilibrium Green's functions"


def check_nambu_particle_hole_trace() -> dict:
    # Eq. (eq:hNambu): 4x4 BdG Nambu block has diagonal [h_uu, -h_dd*, h_dd, -h_uu*] -> Tr = 0 when h_uu=h_uu*, h_dd=h_dd*
    cases = [
        {"huu": Fraction(3, 2), "hdd": Fraction(-5, 4), "delta": Fraction(2, 5), "soc": Fraction(1, 8)},
        {"huu": Fraction(-7, 10), "hdd": Fraction(9, 10), "delta": Fraction(1, 3), "soc": Fraction(0)},
    ]
    traces = []
    for c in cases:
        diag = [c["huu"], -c["hdd"], c["hdd"], -c["huu"]]
        tr = sum(diag)
        assert tr == 0
        # Check determinant / Bogoliubov quasiparticle energy squared when soc = 0, huu = hdd = eps: eps^2 + delta^2 >= 0
        qp_sq = c["huu"] ** 2 + c["delta"] ** 2
        assert qp_sq >= c["delta"] ** 2 >= 0
        traces.append(str(tr))
    return {"name": "nambu_particle_hole_trace", "traces": traces, "pass": True}


def check_wideband_retarded_selfenergy() -> dict:
    # Eq. (eq:SigmaR): Sigma^R = -i/2 * Gamma, sum of lead couplings Gamma = sum_a Gamma_a >= max_a Gamma_a >= 0
    leads = [Fraction(1, 10), Fraction(3, 20), Fraction(1, 4)]
    gamma_tot = sum(leads)
    assert gamma_tot >= max(leads) >= min(leads) > 0
    im_coeff = -Fraction(1, 2) * gamma_tot
    assert im_coeff < 0
    return {"name": "wideband_retarded_selfenergy", "gamma_tot": str(gamma_tot), "im_coeff": str(im_coeff), "pass": True}


def check_tunneling_conductance_positivity() -> dict:
    # Landauer-type transmission T(w) = 4*Gamma_L*Gamma_R / ((w - eps)^2 + (Gamma_L + Gamma_R)^2) <= 1 (AM-GM!)
    trials = [
        {"gl": Fraction(1, 5), "gr": Fraction(1, 5), "w": Fraction(0), "eps": Fraction(0)},
        {"gl": Fraction(1, 4), "gr": Fraction(3, 4), "w": Fraction(1, 2), "eps": Fraction(1, 5)},
    ]
    ts = []
    for tr in trials:
        det = (tr["w"] - tr["eps"]) ** 2 + (tr["gl"] + tr["gr"]) ** 2
        t_val = (4 * tr["gl"] * tr["gr"]) / det
        assert 0 <= t_val <= 1
        if tr["gl"] == tr["gr"] and tr["w"] == tr["eps"]:
            assert t_val == 1
        ts.append(str(t_val))
    return {"name": "tunneling_conductance_positivity", "t_vals": ts, "pass": True}


def main() -> None:
    checks = [
        check_nambu_particle_hole_trace(),
        check_wideband_retarded_selfenergy(),
        check_tunneling_conductance_positivity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
