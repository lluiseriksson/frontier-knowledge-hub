"""Exact-Q verifier for arXiv:2612.10872 (Participatory Budgeting Phragmen Mediant Merge)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10872"
TITLE = "Strategic Merging of Project Proposals in Participatory Budgeting"


def check_phragmen_load_mediant_bound() -> dict:
    # Lemma lem:phragasAVover: (c1 - b1)/s1 <= (c1 + c2 - (b1 + b2))/(s1 + s2) <= (c2 - b2)/s2
    cases = [
        {"c1": Fraction(10), "b1": Fraction(2), "s1": 4, "c2": Fraction(15), "b2": Fraction(3), "s2": 3},
        {"c1": Fraction(8), "b1": Fraction(3), "s1": 5, "c2": Fraction(20), "b2": Fraction(2), "s2": 6},
        {"c1": Fraction(12), "b1": Fraction(4), "s1": 4, "c2": Fraction(12), "b2": Fraction(4), "s2": 4},
    ]
    outs = []
    for c in cases:
        r1 = (c["c1"] - c["b1"]) / c["s1"]
        r2 = (c["c2"] - c["b2"]) / c["s2"]
        rm = (c["c1"] + c["c2"] - (c["b1"] + c["b2"])) / (c["s1"] + c["s2"])
        assert r1 <= rm <= r2
        outs.append({"r1": str(r1), "rm": str(rm), "r2": str(r2)})
    return {"name": "phragmen_load_mediant_bound", "cases": outs, "pass": True}


def check_equal_shares_cap_sum() -> dict:
    # Eq. sum_{v in S(p)} min(b_v, rho * cost(p)) == cost(p) feasibility and budget dominance
    cost = Fraction(60)
    endowments = [Fraction(8), Fraction(15), Fraction(25), Fraction(30)]
    rho = Fraction(1, 3)  # rho * cost = 20
    contrib = [min(b, rho * cost) for b in endowments]
    # Exact feasible check: sum = 8 + 15 + 20 + 20 = 63 >= 60 (choose cap rho = 19/60 -> sum = 8+15+19+19 = 61, 18.5/60 -> 8+15+18.5+18.5 = 60)
    rho_exact = Fraction(37, 120)  # 37/2 = 18.5
    contrib_exact = [min(b, rho_exact * cost) for b in endowments]
    assert sum(contrib_exact) == cost
    assert all(0 <= ci <= bi for ci, bi in zip(contrib_exact, endowments))
    return {"name": "equal_shares_cap_sum", "rho": str(rho_exact), "contribs": [str(x) for x in contrib_exact], "pass": True}


def check_budget_shortfall_lower_bound() -> dict:
    # Eq. sum_{v in S(D)} budget/|V| < cost(D) certifies impossibility without coalition merging
    v_size = 100
    budget = Fraction(500)
    s_d = 12
    c_d = Fraction(75)
    assert s_d * (budget / v_size) < c_d
    return {"name": "budget_shortfall_lower_bound", "gap": str(c_d - s_d * (budget / v_size)), "pass": True}


def main() -> None:
    checks = [
        check_phragmen_load_mediant_bound(),
        check_equal_shares_cap_sum(),
        check_budget_shortfall_lower_bound(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
