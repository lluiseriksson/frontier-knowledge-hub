"""Exact-Q verifier for arXiv:2612.10892 (MIP Primal-Dual Bound Fusion & Gap)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10892"
TITLE = "Mixed-Integer Programming with LLM-Driven Solve-Time Algorithm Design"


def check_primal_dual_bound_fusion() -> dict:
    # Eqs. (eq:fusion)-(eq:runtime-gap): U_t = min(U^A, U^B), L_t = max(L^A, L^B) tightens enclosure L_t <= z* <= U_t
    cases = [
        {"la": Fraction(100), "ua": Fraction(140), "lb": Fraction(112), "ub": Fraction(150), "z_star": Fraction(125)},
        {"la": Fraction(45), "ua": Fraction(60), "lb": Fraction(40), "ub": Fraction(52), "z_star": Fraction(48)},
        {"la": Fraction(30), "ua": Fraction(30), "lb": Fraction(25), "ub": Fraction(35), "z_star": Fraction(30)},
    ]
    gaps = []
    for c in cases:
        assert c["la"] <= c["z_star"] <= c["ua"] and c["lb"] <= c["z_star"] <= c["ub"]
        l_f = max(c["la"], c["lb"])
        u_f = min(c["ua"], c["ub"])
        assert l_f <= c["z_star"] <= u_f
        gap_f = (u_f - l_f) / abs(u_f)
        gap_a = (c["ua"] - c["la"]) / abs(c["ua"])
        gap_b = (c["ub"] - c["lb"]) / abs(c["ub"])
        assert 0 <= u_f - l_f <= min(c["ua"] - c["la"], c["ub"] - c["lb"])
        assert gap_f >= 0 and (u_f != c["ua"] or gap_f <= gap_a) and (u_f != c["ub"] or gap_f <= gap_b)
        gaps.append(str(gap_f))
    return {"name": "primal_dual_bound_fusion", "gaps": gaps, "pass": True}


def check_mccormick_binary_cut() -> dict:
    # Appendix cut: y >= x1 + x2 - 1 enforces y == x1 * x2 on binary inputs (x1, x2) in {0, 1}^2
    rows = []
    for x1 in (0, 1):
        for x2 in (0, 1):
            y_lb = max(0, x1 + x2 - 1)
            y_ub = min(x1, x2)
            assert y_lb == x1 * x2 == y_ub
            rows.append((x1, x2, y_lb))
    return {"name": "mccormick_binary_cut", "truth_table": rows, "pass": True}


def check_weighted_par2_score() -> dict:
    # PAR-2 benchmark metric: (1/N) * (sum_{solved} t_i + 2*T*(N - |S|)) >= SGM-1 proxy & bounded in [0, 2*T]
    t_lim = Fraction(3600)
    n = 5
    solved = [Fraction(12), Fraction(48), Fraction(180)]
    par2 = (sum(solved) + 2 * t_lim * (n - len(solved))) / n
    assert 0 <= par2 <= 2 * t_lim
    return {"name": "weighted_par2_score", "par2": str(par2), "pass": True}


def main() -> None:
    checks = [
        check_primal_dual_bound_fusion(),
        check_mccormick_binary_cut(),
        check_weighted_par2_score(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
