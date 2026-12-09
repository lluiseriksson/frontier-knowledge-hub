"""Exact-Q verifier for arXiv:2612.10850 (Dissipative p-Biharmonic Wave Equation Nehari Depth)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10850"
TITLE = "Finite-time blow-up for a dissipative $p$-biharmonic wave equation with logarithmic nonlinearity at arbitrary positive initial energy"


def check_nehari_potential_depth_decomposition() -> dict:
    # Eq. (2.1)-(2.4): J(u) = (1/q)*I(u) + ((q - p)/(p*q))*||Delta u||_p^p + (1/q^2)*||u||_q^q
    # When 2 < p <= q and I(u) >= 0, J(u) >= ((q - p)/(p*q))*||Delta u||_p^p + (1/q^2)*||u||_q^q > 0
    p, q = Fraction(3), Fraction(4)
    assert 2 < p <= q
    cases = [
        {"du_p": Fraction(16), "u_q": Fraction(8), "log_int": Fraction(10)},   # I(u) = 6 > 0
        {"du_p": Fraction(12), "u_q": Fraction(9), "log_int": Fraction(12)},   # I(u) = 0 on Nehari manifold
    ]
    outs = []
    for c in cases:
        i_val = c["du_p"] - c["log_int"]
        j_val = i_val / q + ((q - p) / (p * q)) * c["du_p"] + c["u_q"] / (q * q)
        e_pot = c["du_p"] / p - c["log_int"] / q + c["u_q"] / (q * q)
        assert j_val == e_pot
        coercive = ((q - p) / (p * q)) * c["du_p"] + c["u_q"] / (q * q)
        assert i_val >= 0 and j_val >= coercive > 0
        outs.append({"i_val": str(i_val), "j_val": str(j_val)})
    return {"name": "nehari_potential_depth_decomposition", "cases": outs, "pass": True}


def check_high_energy_blowup_criterion() -> dict:
    # Theorem t2.2: ||u0||_*^2 + 2*(u0, u1) > E(0) / c_low > 0 guarantees blow-up at arbitrary E(0) > 0
    c_low = Fraction(1, 4)
    e0 = Fraction(10)
    u_star_sq = Fraction(30)
    inner_u0_u1 = Fraction(8)  # lhs = 30 + 16 = 46 > 10 / (1/4) = 40
    lhs = u_star_sq + 2 * inner_u0_u1
    rhs = e0 / c_low
    assert lhs > rhs > 0
    assert c_low * lhs - e0 > 0
    return {"name": "high_energy_blowup_criterion", "lhs": str(lhs), "rhs": str(rhs), "pass": True}


def check_sobolev_exponent_window() -> dict:
    # Condition 2 < p <= q < p*(1 + 4/n) for n=3, p=3 -> 1 + 4/3 = 7/3 -> p*(1+4/n) = 7
    n = 3
    p = Fraction(3)
    upper = p * (1 + Fraction(4, n))
    for q in [Fraction(3), Fraction(4), Fraction(6), Fraction(13, 2)]:
        assert 2 < p <= q < upper
    return {"name": "sobolev_exponent_window", "upper": str(upper), "pass": True}


def main() -> None:
    checks = [
        check_nehari_potential_depth_decomposition(),
        check_high_energy_blowup_criterion(),
        check_sobolev_exponent_window(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
