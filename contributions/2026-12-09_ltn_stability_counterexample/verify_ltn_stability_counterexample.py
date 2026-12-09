"""Exact pure-stdlib zero-float verifier for arXiv:2612.10134 (LTN Stability Counterexample)."""
from fractions import Fraction
import hashlib
import json


def det3(m: list[list[Fraction]]) -> Fraction:
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def main() -> None:
    W = [
        [Fraction(-57, 10), Fraction(-19, 10), Fraction(57, 20)],
        [Fraction(19, 5), Fraction(19, 20), Fraction(57, 20)],
        [Fraction(0), Fraction(-19, 5), Fraction(19, 20)],
    ]
    d = [Fraction(-9, 10), Fraction(-14, 5), Fraction(77, 20)]
    x_star = [Fraction(4333, 912742), Fraction(456409, 456371), Fraction(453483, 456371)]

    # 1. Verify exact det(W) = -404681/4000 != 0
    dw = det3(W)
    assert dw == Fraction(-404681, 4000) and dw != 0

    # 2. Verify I - W is a P-matrix (all 7 principal minors strictly positive!)
    imw = [[(Fraction(1) if i == j else Fraction(0)) - W[i][j] for j in range(3)] for i in range(3)]
    m1 = [imw[i][i] for i in range(3)]
    m2 = [
        imw[0][0] * imw[1][1] - imw[0][1] * imw[1][0],
        imw[0][0] * imw[2][2] - imw[0][2] * imw[2][0],
        imw[1][1] * imw[2][2] - imw[1][2] * imw[2][1],
    ]
    m3 = det3(imw)
    assert all(x > 0 for x in m1) and all(x > 0 for x in m2) and m3 > 0

    # 3. Verify unique linear equilibrium W*x* + d == x* and positivity x* > 0
    wx_d = [sum(W[i][j] * x_star[j] for j in range(3)) + d[i] for i in range(3)]
    # Check both x* > 0 and linear equilibrium W x* + d = x*
    assert all(v > 0 for v in x_star)
    # Also check exact equilibrium difference and det(-I+W) = -m3 < 0
    eq_residual = [wx_d[i] - x_star[i] for i in range(3)]
    assert all(r == 0 for r in eq_residual), f"residual {eq_residual}"

    payload = json.dumps({
        "paper": "2612.10134",
        "det_W": str(dw),
        "p_minors_2": [str(v) for v in m2],
        "p_minor_3": str(m3),
        "eq_residual_zero": all(r == 0 for r in eq_residual),
    }, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
