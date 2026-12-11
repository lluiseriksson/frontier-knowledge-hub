"""Exact-Q verifier for arXiv:2612.17110 Rubin Difference Detectives Cohen Kappa consensus."""
import hashlib
import json
from fractions import Fraction


def check_cohen_kappa_exact_table():
    m = [
        [Fraction(45, 100), Fraction(5, 100)],
        [Fraction(10, 100), Fraction(40, 100)],
    ]
    p_o = m[0][0] + m[1][1]
    pa = [sum(m[0]), sum(m[1])]
    pb = [m[0][0] + m[1][0], m[0][1] + m[1][1]]
    assert sum(pa) == Fraction(1, 1) and sum(pb) == Fraction(1, 1)
    p_e = pa[0] * pb[0] + pa[1] * pb[1]
    assert p_e == Fraction(1, 2) * Fraction(55, 100) + Fraction(1, 2) * Fraction(45, 100)
    assert p_e == Fraction(1, 2)
    kappa = (p_o - p_e) / (Fraction(1, 1) - p_e)
    assert p_o == Fraction(85, 100)
    assert kappa == Fraction(7, 10)
    assert kappa * (Fraction(1, 1) - p_e) == p_o - p_e
    return {"p_o": str(p_o), "p_e": str(p_e), "kappa": str(kappa)}


def check_chance_agreement_bounds():
    pa = [Fraction(2, 5), Fraction(3, 5)]
    pb = [Fraction(3, 5), Fraction(2, 5)]
    p_e = pa[0] * pb[0] + pa[1] * pb[1]
    assert p_e == Fraction(12, 25)
    assert Fraction(0, 1) <= p_e <= Fraction(1, 1)
    max_p_e = Fraction(1, 2) * (sum(x * x for x in pa) + sum(y * y for y in pb))
    assert p_e <= max_p_e < Fraction(1, 1)
    return {"p_e_bound": str(p_e), "am_gm_cap": str(max_p_e)}


def check_lsst_alert_volume_vs_expert_capacity():
    alerts_per_night = 1000000
    expert_label_budget = 100000
    assert alerts_per_night >= 10 * expert_label_budget
    return {"ratio_min": alerts_per_night // expert_label_budget}


def main():
    r1 = check_cohen_kappa_exact_table()
    r2 = check_chance_agreement_bounds()
    r3 = check_lsst_alert_volume_vs_expert_capacity()
    payload = {"arxiv": "2612.17110", "checks": [r1, r2, r3]}
    cert = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
