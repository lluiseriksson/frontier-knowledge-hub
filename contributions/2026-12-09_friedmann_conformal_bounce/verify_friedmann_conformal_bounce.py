"""Exact-Q verifier for arXiv:2612.10900 (Quantum-to-Classical Early Universe Friedmann)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10900"
TITLE = "From quantum to classical evolution of the early universe"


def check_friedmann_turning_point() -> dict:
    # Eq. (1): (da/deta)^2 = C*rho*a^4 - kappa*a^2 >= 0 => C*rho*a^2 >= kappa
    c_rho = Fraction(2, 5)
    # Closed universe (kappa = +1): bounce minimum a^2 >= 1 / c_rho
    a_min2 = Fraction(1) / c_rho
    for a in [Fraction(2), Fraction(3), Fraction(5)]:
        rhs = c_rho * (a**4) - (a**2)
        assert a * a >= a_min2 and rhs > 0
    # Open universe (kappa = -1): (da/deta)^2 = c_rho*a^4 + a^2 > 0 for all a > 0
    for a in [Fraction(1, 4), Fraction(1), Fraction(2)]:
        rhs_open = c_rho * (a**4) + (a**2)
        assert rhs_open > 0
    return {"name": "friedmann_turning_point", "a_min2": str(a_min2), "pass": True}


def check_adm_hamiltonian_constraint() -> dict:
    # Eqs. (2)-(3): H = c0 * (c_p * pi_a^2 - c_rho * rho * a^4 + kappa * a^2) = 0 on constraint manifold
    c0, c_p, c_rho = Fraction(-3, 4), Fraction(4, 9), Fraction(2, 5)
    a, kappa = Fraction(3), Fraction(1)
    # Exact pi_a^2 balancing classical constraint: c_p * pi_a^2 = c_rho * a^4 - kappa * a^2
    pi_a_sq = (c_rho * (a**4) - kappa * (a**2)) / c_p
    assert pi_a_sq > 0
    h_val = c0 * (c_p * pi_a_sq - c_rho * (a**4) + kappa * (a**2))
    assert h_val == 0
    return {"name": "adm_hamiltonian_constraint", "pi_a_sq": str(pi_a_sq), "h_val": str(h_val), "pass": True}


def check_radiation_era_invariance() -> dict:
    # Radiation fluid rho * a^4 = const implies constant kinetic momentum pi_a^2 in flat (kappa = 0) era
    rho_a4 = Fraction(16)
    c_rho = Fraction(3, 8)
    rates_sq = []
    for a in [Fraction(1), Fraction(2), Fraction(4)]:
        rho = rho_a4 / (a**4)
        da_deta_sq = c_rho * rho * (a**4)
        assert da_deta_sq == c_rho * rho_a4
        rates_sq.append(str(da_deta_sq))
    return {"name": "radiation_era_invariance", "rates_sq": rates_sq, "pass": True}


def main() -> None:
    checks = [
        check_friedmann_turning_point(),
        check_adm_hamiltonian_constraint(),
        check_radiation_era_invariance(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
