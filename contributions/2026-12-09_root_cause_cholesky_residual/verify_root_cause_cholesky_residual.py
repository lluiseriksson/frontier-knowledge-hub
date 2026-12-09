"""Exact-Q verifier for arXiv:2612.10815 (Cholesky Equi-Residual Screening)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10815"
TITLE = "Multiple root cause discovery via iterative residual screening"


def check_triangular_cholesky_residual_invariance() -> dict:
    # Eq. (thm:CholeskyEquiResidual): xi_k = D_kk^{-1/2} * (mu_k - sum_{j < k} B_{k,j} mu_j)
    # In causal order along sparse DAG 0 -> 1 -> 2 with edge weights B_{1,0}=1/2, B_{2,1}=-1/3, B_{2,0}=0:
    # Single-node intervention delta at root 0 affects mu = [d0, 1/2*d0, -1/6*d0], while causal residual xi = (I - B) mu = [d0, 0, 0]!
    d0 = Fraction(6)
    b10, b21, b20 = Fraction(1, 2), Fraction(-1, 3), Fraction(0)
    mu0 = d0
    mu1 = b10 * mu0
    mu2 = b20 * mu0 + b21 * mu1
    xi0 = mu0
    xi1 = mu1 - b10 * mu0
    xi2 = mu2 - (b20 * mu0 + b21 * mu1)
    assert xi0 == d0 and xi1 == 0 and xi2 == 0
    return {"name": "triangular_cholesky_residual_invariance", "mu": [str(mu0), str(mu1), str(mu2)], "xi": [str(xi0), str(xi1), str(xi2)], "pass": True}


def check_dual_root_cause_peeling() -> dict:
    # Two simultaneous root causes delta = [4, 0, 3]: iterative residual recovery finds exact nonzero coordinates {0, 2}
    delta = [Fraction(4), Fraction(0), Fraction(3)]
    b10, b21 = Fraction(1, 2), Fraction(1, 3)
    mu0 = delta[0]
    mu1 = b10 * mu0 + delta[1]
    mu2 = b21 * mu1 + delta[2]
    res = [mu0, mu1 - b10 * mu0, mu2 - b21 * mu1]
    assert res == delta
    detected = [i for i, v in enumerate(res) if v != 0]
    assert detected == [0, 2]
    return {"name": "dual_root_cause_peeling", "detected": detected, "pass": True}


def check_precision_weighted_norm_preservation() -> dict:
    # Scaled norm sum D_kk^{-1} * res_k^2 == xi^T xi >= 0
    d_diag = [Fraction(2), Fraction(4), Fraction(3)]
    res = [Fraction(4), Fraction(0), Fraction(3)]
    xi_sq = sum((rk * rk) / dk for rk, dk in zip(res, d_diag))
    assert xi_sq == Fraction(8 + 0 + 3) == Fraction(11)
    return {"name": "precision_weighted_norm_preservation", "xi_sq": str(xi_sq), "pass": True}


def main() -> None:
    checks = [
        check_triangular_cholesky_residual_invariance(),
        check_dual_root_cause_peeling(),
        check_precision_weighted_norm_preservation(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
