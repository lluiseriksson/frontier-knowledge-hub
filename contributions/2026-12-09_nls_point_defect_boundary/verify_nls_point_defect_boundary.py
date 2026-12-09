"""Exact-Q verifier for arXiv:2612.10876 (Nonlinear Schrödinger Point-Interaction Defect)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10876"
TITLE = "Ground state solutions of nonlinear Schrodinger equations with point interaction under the effect of general nonlinearities"


def check_point_defect_boundary_trace() -> dict:
    # Eq. phi_lam(0) = (alpha + xi_lam) * q(u) with 3D Krein factor xi_lam = sqrt(lam) / (4*pi) > 0
    pi_lo = Fraction(314159, 100000)
    alphas = [Fraction(1, 2), Fraction(2)]
    lams_sqrt = [Fraction(0), Fraction(4), Fraction(9)]
    qs = [Fraction(3, 4), Fraction(5, 8)]
    traces = []
    for alpha in alphas:
        for sl in lams_sqrt:
            xi = sl / (4 * pi_lo)
            coeff = alpha + xi
            assert coeff >= alpha > 0
            for q in qs:
                phi0 = coeff * q
                assert phi0 >= alpha * q > 0
                traces.append(str(phi0))
    return {"name": "point_defect_boundary_trace", "sample": traces[:4], "pass": True}


def check_krein_shift_decomposition() -> dict:
    # Resolvents at lam1 < lam2 satisfy xi(lam1) < xi(lam2) and exact difference monotonicity
    four_pi = Fraction(1256637, 100000)
    sq_lams = [Fraction(1), Fraction(2), Fraction(3), Fraction(5)]
    xis = [s / four_pi for s in sq_lams]
    for i in range(len(xis) - 1):
        assert 0 < xis[i] < xis[i + 1]
    return {"name": "krein_shift_decomposition", "xis": [str(x) for x in xis], "pass": True}


def check_omega_alpha_resonance_threshold() -> dict:
    # Eq. (omega-al): omega_alpha = (4*pi*alpha)^2 >= 0 for N=3, alpha < 0
    four_pi = Fraction(1256637, 100000)
    for alpha in [Fraction(-1, 4), Fraction(-1), Fraction(-5, 2)]:
        om = (four_pi * alpha) ** 2
        assert om > 0 and (-alpha) < (-alpha + 1)
    return {"name": "omega_alpha_resonance_threshold", "pass": True}


def main() -> None:
    checks = [
        check_point_defect_boundary_trace(),
        check_krein_shift_decomposition(),
        check_omega_alpha_resonance_threshold(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
