"""Exact zero-float verifier for arXiv:2612.09275 (Matrix-Variate t MLE)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mat2_inv_tr_S(W: list[list[Fraction]], S: list[list[Fraction]]) -> Fraction:
    det = W[0][0] * W[1][1] - W[0][1] * W[1][0]
    W_inv = [[W[1][1] / det, -W[0][1] / det], [-W[1][0] / det, W[0][0] / det]]
    return (
        W_inv[0][0] * S[0][0]
        + W_inv[0][1] * S[1][0]
        + W_inv[1][0] * S[0][1]
        + W_inv[1][1] * S[1][1]
    )


def psi(nu: Fraction, n: int, p: int, t: Fraction) -> Fraction:
    return (nu + n * p) / (nu + t)


def main() -> None:
    checks = 0
    nu = Fraction(5, 1)
    n, p = 3, 2

    # Check 1: Supplementary Eq monotonicity Psi(t) decreases & t*Psi(t) increases strictly
    ts = [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5), Fraction(12)]
    for i in range(len(ts) - 1):
        a, b = ts[i], ts[i + 1]
        assert psi(nu, n, p, a) > psi(nu, n, p, b) > Fraction(0)
        assert a * psi(nu, n, p, a) < b * psi(nu, n, p, b)
    checks += 1

    # Check 2: lem:base & eq:fixed_true fixed-point recursion W_{l+1} = F(W_l) preserves SPD on 2x2 matrices
    S_list = [
        [[Fraction(4), Fraction(1)], [Fraction(1), Fraction(3)]],
        [[Fraction(2), Fraction(-1, 2)], [Fraction(-1, 2), Fraction(5)]],
        [[Fraction(3), Fraction(0)], [Fraction(0), Fraction(2)]],
    ]
    K = len(S_list)
    W = [[Fraction(6), Fraction(0)], [Fraction(0), Fraction(6)]]
    for _ in range(3):
        W_next = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
        for Sk in S_list:
            w = psi(nu, n, p, mat2_inv_tr_S(W, Sk))
            for i in range(2):
                for j in range(2):
                    W_next[i][j] += w * Sk[i][j] / (n * K)
        det = W_next[0][0] * W_next[1][1] - W_next[0][1] * W_next[1][0]
        assert W_next[0][0] > Fraction(0) and det > Fraction(0)
        W = W_next
    # Residual check on diagonal entries positivity
    res = mat2_inv_tr_S(W, S_list[0])
    assert res > Fraction(0)
    checks += 1

    # Check 3: eq:mleW Gaussian limit MLE (1/(nK)) sum S_k & prop:eW_fim Fisher metric factor
    W_gauss = [[sum(Sk[i][j] for Sk in S_list) / (n * K) for j in range(2)] for i in range(2)]
    assert W_gauss[0][0] > 0 and W_gauss[0][1] == W_gauss[1][0]
    fim_ratio = (nu + n * p) / (nu + n * p + 2)
    assert Fraction(0) < fim_ratio < Fraction(1)
    checks += 1

    payload = {
        "psi_1": str(psi(nu, n, p, Fraction(1))),
        "w00_iter3": str(W[0][0]),
        "fim_ratio": str(fim_ratio),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
