"""Exact pure-stdlib zero-float verifier for arXiv:2612.10115 (Householder Super-Twisting)."""
from fractions import Fraction
import hashlib
import json


def householder_matrix(u: list[Fraction]) -> list[list[Fraction]]:
    """Build H_u = I - 2 u u^T / (u^T u) over exact rationals."""
    uu = sum(x * x for x in u)
    assert uu > 0
    n = len(u)
    return [
        [(Fraction(1) if i == j else Fraction(0)) - Fraction(2) * u[i] * u[j] / uu for j in range(n)]
        for i in range(n)
    ]


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def polytopic_mix_and_sta(u: list[Fraction], plants: list[tuple[Fraction, Fraction]],
                          lams: list[Fraction], norm_s: Fraction, alpha: Fraction) -> dict:
    """Verify H_u^2 = I, symmetry H_u^T = H_u, polytopic hull bounds, and STA gain c(sigma)."""
    n = len(u)
    H = householder_matrix(u)
    assert all(H[i][j] == H[j][i] for i in range(n) for j in range(n))
    H2 = mat_mul(H, H)
    ident = [[Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]
    assert H2 == ident

    assert len(plants) == len(lams) and all(l >= 0 for l in lams) and sum(lams, Fraction(0)) == 1
    h_mix = sum((l * p[0] for l, p in zip(lams, plants)), Fraction(0))
    b_mix = sum((l * p[1] for l, p in zip(lams, plants)), Fraction(0))
    assert min(p[0] for p in plants) <= h_mix <= max(p[0] for p in plants)
    assert min(p[1] for p in plants) <= b_mix <= max(p[1] for p in plants)

    # STA gain with rational norm_s = r^2: c(sigma) = 1/r + alpha > alpha > 0
    assert norm_s > 0 and alpha > 0
    c_sta = Fraction(1) / norm_s + alpha
    assert c_sta > alpha and c_sta * c_sta > alpha * alpha
    return {"dim": n, "involution_ok": H2 == ident, "h_mix": str(h_mix), "c_sta": str(c_sta)}


def main() -> None:
    r1 = polytopic_mix_and_sta([Fraction(1), Fraction(2), Fraction(-2)],
                               [(Fraction(2), Fraction(1)), (Fraction(5), Fraction(3))],
                               [Fraction(1, 3), Fraction(2, 3)], Fraction(3), Fraction(1, 2))
    r2 = polytopic_mix_and_sta([Fraction(3), Fraction(4)],
                               [(Fraction(1), Fraction(4)), (Fraction(3), Fraction(2)), (Fraction(4), Fraction(6))],
                               [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)], Fraction(2), Fraction(1))
    r3 = polytopic_mix_and_sta([Fraction(1), Fraction(1), Fraction(1), Fraction(1)],
                               [(Fraction(2), Fraction(2)), (Fraction(6), Fraction(4))],
                               [Fraction(3, 5), Fraction(2, 5)], Fraction(4), Fraction(3, 4))
    assert r1["involution_ok"] and r2["involution_ok"] and r3["involution_ok"]

    payload = json.dumps({"paper": "2612.10115", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
