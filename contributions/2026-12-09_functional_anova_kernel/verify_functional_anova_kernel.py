"""Exact-Q verifier for arXiv:2612.10838 (Two-Way Functional ANOVA Additive Gaussian Processes)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10838"
TITLE = "Additive Gaussian processes for two-way functional ANOVA: Application to a mineral flotation experiment"


def check_two_way_anova_identifiability() -> dict:
    # Eq. (eq:401): f(x, c, d) = mu(x) + alpha(x, c) + beta(x, d) + gamma(x, c, d)
    # Zero-sum ANOVA identifiability constraints: sum_c alpha = 0, sum_d beta = 0, sum_c gamma = 0, sum_d gamma = 0
    cell = {
        (0, 0): Fraction(5), (0, 1): Fraction(9),
        (1, 0): Fraction(7), (1, 1): Fraction(3),
    }
    mu = sum(cell.values()) / 4  # 6
    alpha = {c: (cell[(c, 0)] + cell[(c, 1)]) / 2 - mu for c in (0, 1)}  # {0: 1, 1: -1}
    beta = {d: (cell[(0, d)] + cell[(1, d)]) / 2 - mu for d in (0, 1)}   # {0: 0, 1: 0}
    gamma = {(c, d): cell[(c, d)] - mu - alpha[c] - beta[d] for c in (0, 1) for d in (0, 1)}
    assert sum(alpha.values()) == 0 and sum(beta.values()) == 0
    assert all(gamma[(c, 0)] + gamma[(c, 1)] == 0 for c in (0, 1))
    assert all(gamma[(0, d)] + gamma[(1, d)] == 0 for d in (0, 1))
    # Total sum-of-squares orthogonality breakdown:
    ss_tot = sum((cell[(c, d)] - mu) ** 2 for c in (0, 1) for d in (0, 1))
    ss_a = sum(2 * alpha[c] ** 2 for c in (0, 1))
    ss_b = sum(2 * beta[d] ** 2 for d in (0, 1))
    ss_ab = sum(gamma[(c, d)] ** 2 for c in (0, 1) for d in (0, 1))
    assert ss_tot == ss_a + ss_b + ss_ab
    return {"name": "two_way_anova_identifiability", "mu": str(mu), "ss_tot": str(ss_tot), "pass": True}


def check_categorical_indicator_psd() -> dict:
    # Eqs. (eq_kcat)-(eq_kcat_corr): indicator kernel k_cat(c, c') in {0, 1} and correlated kernel 1_{c=c'} + rho * 1_{c!=c'}
    rho = Fraction(2, 5)
    # 2x2 Gram matrix [[1, rho], [rho, 1]] is PSD for |rho| <= 1: det = 1 - rho^2 >= 0, quadratic form v^T K v >= 0
    v = [Fraction(3, 2), Fraction(-1, 2)]
    quad = v[0] ** 2 + v[1] ** 2 + 2 * rho * v[0] * v[1]
    det = 1 - rho ** 2
    assert det > 0 and quad >= 0
    return {"name": "categorical_indicator_psd", "det": str(det), "quad": str(quad), "pass": True}


def check_tensor_product_kernel_bounds() -> dict:
    # Eq. (eq_kernel_int): k_{inf x cat}((x, c), (x', c')) = k_inf(x, x') * k_cat(c, c')
    k_cont = Fraction(4, 5)
    for k_cat in [Fraction(1), Fraction(2, 5), Fraction(0)]:
        prod = k_cont * k_cat
        assert 0 <= prod <= k_cont
    return {"name": "tensor_product_kernel_bounds", "pass": True}


def main() -> None:
    checks = [
        check_two_way_anova_identifiability(),
        check_categorical_indicator_psd(),
        check_tensor_product_kernel_bounds(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
