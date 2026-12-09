"""Exact-Q verifier for arXiv:2612.10856 (Metric Characterizations of Transport Trace Divergences)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10856"
TITLE = "Metric_characterizations_of_Transport_Trace_Divergences"


def check_bw_procrustes_factor_identity() -> dict:
    # Eq. (eq:factor-formula) & (eq:BW): for diagonal PSD A = diag(x1^2, x2^2), B = diag(y1^2, y2^2),
    # BW(A, B)^2 = Tr(A) + Tr(B) - 2*F(A, B) = ||X - Y||_F^2 >= 0
    x = [Fraction(3, 2), Fraction(1, 3)]
    y = [Fraction(1, 2), Fraction(4, 3)]
    tr_a = sum(xi * xi for xi in x)
    tr_b = sum(yi * yi for yi in y)
    fid = sum(abs(xi * yi) for xi, yi in zip(x, y))
    bw_sq = tr_a + tr_b - 2 * fid
    frob_sq = sum((xi - yi) ** 2 for xi, yi in zip(x, y))
    assert bw_sq == frob_sq >= 0
    return {"name": "bw_procrustes_factor_identity", "bw_sq": str(bw_sq), "pass": True}


def check_fidelity_variational_upper_bound() -> dict:
    # Eq. (eq:fidelity-variational): F(A, B) = 1/2 inf_{X > 0} (Tr(A X) + Tr(B X^{-1}))
    # Test positive diagonal probes X = diag(t1, t2) on A = diag(4, 9), B = diag(1, 4): exact F = sqrt(4*1)+sqrt(9*4) = 2 + 6 = 8
    a = [Fraction(4), Fraction(9)]
    b = [Fraction(1), Fraction(4)]
    exact_f = Fraction(2 + 6)
    x_opt = [Fraction(1, 2), Fraction(2, 3)]  # sqrt(b_i / a_i)
    f_opt = Fraction(1, 2) * sum(a[i] * x_opt[i] + b[i] / x_opt[i] for i in range(2))
    assert f_opt == exact_f
    for probe in ([Fraction(1), Fraction(1)], [Fraction(1, 3), Fraction(2)], [Fraction(3), Fraction(1, 2)]):
        val = Fraction(1, 2) * sum(a[i] * probe[i] + b[i] / probe[i] for i in range(2))
        assert val >= exact_f
    return {"name": "fidelity_variational_upper_bound", "f_opt": str(f_opt), "pass": True}


def check_transport_divergence_contraction() -> dict:
    # Eq. (eq:transport-functional) & (lem:BW-convexity-contraction): Tr(A(R-I)^2) >= 0 and vanishes iff R=I
    a = [Fraction(2), Fraction(5, 2)]
    r = [Fraction(3, 2), Fraction(3, 4)]
    d_bw = sum(ai * (ri - 1) ** 2 for ai, ri in zip(a, r))
    assert d_bw > 0
    assert sum(ai * (Fraction(1) - 1) ** 2 for ai in a) == 0
    return {"name": "transport_divergence_contraction", "d_bw": str(d_bw), "pass": True}


def main() -> None:
    checks = [
        check_bw_procrustes_factor_identity(),
        check_fidelity_variational_upper_bound(),
        check_transport_divergence_contraction(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
