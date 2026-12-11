"""Exact-Q verifier for arXiv:2612.17083 Hierarchical Calibration via Graph Regularization."""
import hashlib
import json
from fractions import Fraction


def check_hinge_spline_continuity_identity():
    c = Fraction(1, 2)
    for x in [Fraction(0, 1), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1)]:
        z_minus = min(x - c, Fraction(0, 1))
        z_plus = max(x - c, Fraction(0, 1))
        assert z_minus + z_plus == x - c
        assert z_minus <= 0 and z_plus >= 0
    return {"knot_c": str(c)}


def check_graph_laplacian_penalty_and_posterior():
    lam = Fraction(2, 5)
    diffs = [Fraction(1, 4), Fraction(-1, 2), Fraction(3, 4)]
    penalty = Fraction(1, 2) * lam * sum(d * d for d in diffs)
    assert penalty == Fraction(7, 40)
    assert penalty >= 0
    # Posterior gamma shape exponent r + (3/2)*|E| - 1 for r=2, |E|=4
    shape_exp = Fraction(2, 1) + Fraction(3, 2) * 4 - 1
    assert shape_exp == Fraction(7, 1)
    return {"penalty": str(penalty), "shape_exp": str(shape_exp)}


def check_finite_sample_error_bound():
    lam = Fraction(1, 5)
    kappa = Fraction(2, 1)
    n_min = 25
    d_lap_norm = Fraction(5, 2)
    b_bound = Fraction(3, 1)
    n_tot = 100  # 4 groups * 25; sqrt(100) = 10
    sqrt_n_tot = 10
    err_bound = (lam / (kappa * n_min)) * d_lap_norm + (b_bound * sqrt_n_tot) / (kappa * n_min)
    assert err_bound == Fraction(1, 100) + Fraction(3, 5) == Fraction(61, 100)
    assert n_tot >= 4 * n_min
    return {"err_bound": str(err_bound)}


def main():
    r1 = check_hinge_spline_continuity_identity()
    r2 = check_graph_laplacian_penalty_and_posterior()
    r3 = check_finite_sample_error_bound()
    payload = {"arxiv": "2612.17083", "checks": [r1, r2, r3]}
    cert = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
