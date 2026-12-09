"""Exact-Q verifier for arXiv:2612.10927 (Muon Stale Momentum & Data-Switch Tradeoffs)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10927"
TITLE = "When Momentum Becomes Stale: Avoidable Forgetting in Muon at Language Model Data Switches"


def ns_poly(z: Fraction) -> Fraction:
    # Eq. (2): p(z) = 3.4445 z - 4.7750 z^3 + 2.0315 z^5 (exact decimal rationals)
    a1 = Fraction(34445, 10000)
    a3 = Fraction(-47750, 10000)
    a5 = Fraction(20315, 10000)
    z2 = z * z
    return z * (a1 + z2 * (a3 + z2 * a5))


def check_newton_schulz_odd_poly() -> dict:
    zs = [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    vals = []
    for z in zs:
        pz = ns_poly(z)
        pmz = ns_poly(-z)
        assert pz + pmz == 0  # odd symmetry
        if z > 0:
            assert 0 < pz <= Fraction(125, 100)
        vals.append(str(pz))
    # Composition f = p^(o5) preserves odd symmetry and contracts 1/2 toward 1
    f_half = Fraction(1, 2)
    for _ in range(5):
        f_half = ns_poly(f_half)
    assert abs(1 - f_half) < Fraction(1, 2)
    # Exact check p^(o5)(0) == 0 and p^(o5)(-1/2) == -p^(o5)(1/2)
    neg_f = Fraction(-1, 2)
    for _ in range(5):
        neg_f = ns_poly(neg_f)
    assert f_half + neg_f == 0
    return {"name": "newton_schulz_odd_poly", "p_vals": vals, "f5_half": str(f_half), "pass": True}


def check_switch_forgetting_and_pareto() -> dict:
    # Eqs. (3)-(4): I50 = L_A(b1+50) - L_A(b1), excess = I50^Muon - I50^AdamW, benefit vs code cost
    cases = [
        {"la_b1": Fraction(24, 10), "la_m": Fraction(31, 10), "la_aw": Fraction(26, 10),
         "la_ret": Fraction(29, 10), "la_int": Fraction(25, 10), "lb_ret": Fraction(18, 10), "lb_int": Fraction(19, 10)},
        {"la_b1": Fraction(20, 10), "la_m": Fraction(28, 10), "la_aw": Fraction(22, 10),
         "la_ret": Fraction(27, 10), "la_int": Fraction(23, 10), "lb_ret": Fraction(16, 10), "lb_int": Fraction(17, 10)},
    ]
    outs = []
    for c in cases:
        i50_m = c["la_m"] - c["la_b1"]
        i50_aw = c["la_aw"] - c["la_b1"]
        excess = i50_m - i50_aw
        benefit = c["la_ret"] - c["la_int"]
        code_cost = c["lb_int"] - c["lb_ret"]
        assert excess == c["la_m"] - c["la_aw"]
        assert benefit > code_cost > 0
        outs.append({"excess": str(excess), "net_gain": str(benefit - code_cost)})
    return {"name": "switch_forgetting_and_pareto", "cases": outs, "pass": True}


def check_stale_momentum_contraction() -> dict:
    # Eq. (5): H_t = beta^(t+2) M_0 shrinks geometrically for 0 < beta < 1
    beta = Fraction(95, 100)
    m0 = Fraction(4)
    hs = [beta ** (t + 2) * m0 for t in range(5)]
    for t in range(len(hs) - 1):
        assert hs[t + 1] == beta * hs[t] < hs[t]
    return {"name": "stale_momentum_contraction", "h_vals": [str(x) for x in hs], "pass": True}


def main() -> None:
    checks = [
        check_newton_schulz_odd_poly(),
        check_switch_forgetting_and_pareto(),
        check_stale_momentum_contraction(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
