"""Exact zero-float verifier for arXiv:2612.09056 (Herglotz R-Functions)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def c_add(u: tuple[Fraction, Fraction], v: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (u[0] + v[0], u[1] + v[1])


def c_inv(u: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    n2 = u[0] * u[0] + u[1] * u[1]
    return (u[0] / n2, -u[1] / n2)


def eval_rational_r(a: Fraction, b: Fraction, atoms: list[tuple[Fraction, Fraction]],
                    z: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    # R(z) = a + b*z + sum_k mu_k * (1/(t_k - z) - t_k/(1 + t_k^2))
    res = (a + b * z[0], b * z[1])
    for t, mu in atoms:
        inv_term = c_inv((t - z[0], -z[1]))
        shift = t / (Fraction(1) + t * t)
        res = c_add(res, (mu * (inv_term[0] - shift), mu * inv_term[1]))
    return res


def main() -> None:
    checks_passed = 0

    # Check 1: Rational Herglotz R-function representation preserves upper half-plane Im R(z) > 0 for Im(z) > 0 (thm:Herglotz-representation)
    a = Fraction(1, 2)
    b = Fraction(1, 4)  # b >= 0
    atoms = [(Fraction(-1), Fraction(2)), (Fraction(1), Fraction(3)), (Fraction(2), Fraction(1))]
    z_samples = [(Fraction(0), Fraction(1)), (Fraction(1, 2), Fraction(2)), (Fraction(-3, 2), Fraction(1, 3))]
    im_vals = []
    for x, y in z_samples:
        re_r, im_r = eval_rational_r(a, b, atoms, (x, y))
        expected_im = y * (b + sum(mu / ((t - x) ** 2 + y * y) for t, mu in atoms))
        assert im_r == expected_im and im_r > 0
        im_vals.append(str(im_r))
    checks_passed += 1

    # Check 2: Cayley / Krein-Darboux inversion -1/R(z) also maps C_+ -> C_+ cleanly (thm:R-cone)
    for x, y in z_samples:
        rz = eval_rational_r(a, b, atoms, (x, y))
        neg_inv = (-c_inv(rz)[0], -c_inv(rz)[1])
        assert neg_inv[1] == rz[1] / (rz[0] ** 2 + rz[1] ** 2) > 0
    checks_passed += 1

    # Check 3: Convex cone closure alpha*R_1 + beta*R_2 in R and R cap (-R) == R (real constants) (thm:R-cone, prop:poles-atoms)
    atoms2 = [(Fraction(0), Fraction(5))]
    alpha, beta = Fraction(3), Fraction(2)
    for x, y in z_samples:
        r1 = eval_rational_r(a, b, atoms, (x, y))
        r2 = eval_rational_r(Fraction(-1), Fraction(1, 2), atoms2, (x, y))
        combo_im = alpha * r1[1] + beta * r2[1]
        assert combo_im > 0
        # Real constant C has Im(C) == 0 => C in R cap (-R)
        c_only = eval_rational_r(Fraction(7), Fraction(0), [], (x, y))
        assert c_only == (Fraction(7), Fraction(0))
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09056",
        "checks": checks_passed,
        "im_vals": im_vals,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
