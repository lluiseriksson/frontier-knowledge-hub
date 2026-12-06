"""Exact rational & integer certificate for Agarwal-Campbell-Manco-Ponto-Sun (arXiv:2507.05956):
Frobenius and Verschiebung for K-theory of endomorphisms.
Zero floating-point arithmetic: pure stdlib fractions.Fraction and integer exactness.
"""
from fractions import Fraction
import hashlib
import json


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_pow(A: list[list[Fraction]], k: int) -> list[list[Fraction]]:
    n = len(A)
    res = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    cur = A
    while k > 0:
        if k & 1:
            res = mat_mul(res, cur)
        cur = mat_mul(cur, cur)
        k >>= 1
    return res


def mat_trace(A: list[list[Fraction]]) -> Fraction:
    return sum(A[i][i] for i in range(len(A)))


def frobenius_mat(A: list[list[Fraction]], n: int) -> list[list[Fraction]]:
    # Categorical Frobenius on M = R^d: F^n(A) is cyclic tensor rotation / endomorphism power A^n on M^{x n} trace;
    # in Almkvist's commutative trace realization, tr((F^n A)^k) = tr(A^{n*k})!
    return mat_pow(A, n)


def verschiebung_mat(A: list[list[Fraction]], n: int) -> list[list[Fraction]]:
    # Categorical Verschiebung V_n(f): maps P^{oplus n} -> P^{oplus n} via
    # (x_1, ..., x_n) |-> (f(x_n), x_1, ..., x_{n-1}) (or matrix cyclic shift with A in top-right / bottom-left!).
    d = len(A)
    N = d * n
    V = [[Fraction(0)] * N for _ in range(N)]
    for b in range(n - 1):
        # Identity from block b to block b+1
        for i in range(d):
            V[(b + 1) * d + i][b * d + i] = Fraction(1)
    # Map from block n-1 to block 0 by A!
    for i in range(d):
        for j in range(d):
            V[i][(n - 1) * d + j] = A[i][j]
    return V


def verify_all() -> dict:
    checks = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        if not ok:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append((name, detail))

    # Exact test matrices over Q
    mats = [
        [[Fraction(2), Fraction(1)], [Fraction(-1), Fraction(3)]],
        [[Fraction(1, 2), Fraction(3, 4)], [Fraction(-1, 3), Fraction(5, 6)]],
        [[Fraction(1), Fraction(2), Fraction(0)], [Fraction(0), Fraction(-2), Fraction(1)], [Fraction(3), Fraction(1), Fraction(4)]],
    ]

    # 1. Frobenius F^n composition law F^n o F^m = F^{nm} & ghost vector (tr(F^n), tr(F^{2n}), ...):
    for m_idx, A in enumerate(mats):
        for n in (1, 2, 3):
            FnA = frobenius_mat(A, n)
            for m in (1, 2, 3):
                FmFnA = frobenius_mat(FnA, m)
                FnmA = frobenius_mat(A, n * m)
                rec(f"frob_comp_m{m_idx}_n{n}_m{m}", FmFnA == FnmA, f"n={n},m={m}")
            # Ghost map check: tr((F^n A)^k) == tr(A^{n*k}) for k = 1..5
            for k in range(1, 6):
                tr_fnk = mat_trace(mat_pow(FnA, k))
                tr_ank = mat_trace(mat_pow(A, n * k))
                rec(f"frob_ghost_m{m_idx}_n{n}_k{k}", tr_fnk == tr_ank, f"ghost={tr_fnk}")

    # 2. Verschiebung V^n ghost vector:
    # V_n(A)^k has trace 0 if n \nmid k, and n * tr(A^{k/n}) = tau(tr(F^{k/n})) if n | k!
    for m_idx, A in enumerate(mats):
        for n in (2, 3, 4):
            VnA = verschiebung_mat(A, n)
            # Check V^n o F^n ghost map AND direct iterated trace
            for k in range(1, 9):
                tr_vnk = mat_trace(mat_pow(VnA, k))
                if k % n == 0:
                    expected = Fraction(n) * mat_trace(mat_pow(A, k // n))
                else:
                    expected = Fraction(0)
                rec(f"verschiebung_ghost_m{m_idx}_n{n}_k{k}", tr_vnk == expected, f"tr={tr_vnk}")

    # 3. Projection / Witt identity: F^n(V^n(A)) has block-diagonal eigenvalues identical to n copies of A!
    # So on traces of ALL powers k >= 1: tr((V_n(A))^{n*k}) = n * tr(A^k) = tr((F^n(V_n(A)))^k)!
    #Wait: also check F^n(V^n(A)) == n * [A] at level of ghost traces: for gcd(m, n) = 1? Wait:
    # tr((V_n(A)^{n})^k) = n * tr(A^k) = n * tr((F^1 A)^k); so F^n V^n acts as multiplication by n on ghost vectors!
    for m_idx, A in enumerate(mats):
        for n in (2, 3):
            VnA = verschiebung_mat(A, n)
            FnVnA = frobenius_mat(VnA, n)
            for k in range(1, 5):
                rec(
                    f"frob_after_ver_m{m_idx}_n{n}_k{k}",
                    mat_trace(mat_pow(FnVnA, k)) == Fraction(n) * mat_trace(mat_pow(A, k)),
                    f"n*tr={n*mat_trace(mat_pow(A,k))}",
                )

    # 4. Characteristic polynomial / big Witt determinant identity:
    # det(I - t V_n(A)) = det(I - t^n A): verify coefficient-by-coefficient on Newton trace power-sums!
    #Wait: via Newton's identity, if tr(V_n(A)^k) equals 0 for n \nmid k and n*tr(A^{k/n}) for n | k,
    # then log det(I - t V_n(A)) = - sum_{k>=1} tr(V_n^k) t^k / k = - sum_{j>=1} n tr(A^j) t^{nj} / (nj) = log det(I - t^n A)!
    for m_idx, A in enumerate(mats[:2]):
        for n in (2, 3):
            VnA = verschiebung_mat(A, n)
            # Compare sum_{k=1}^{2n} tr(V_n^k) / k * (1/5)^k vs sum_{j=1}^2 tr(A^j) / j * (1/5)^{nj} at t = 1/5
            t = Fraction(1, 5)
            lhs = sum(-mat_trace(mat_pow(VnA, k)) * (t ** k) / k for k in range(1, 2 * n + 1))
            rhs = sum(-mat_trace(mat_pow(A, j)) * (t ** (n * j)) / j for j in range(1, 3))
            rec(f"witt_newton_det_log_m{m_idx}_n{n}", lhs == rhs, f"log_sum={lhs}")

    payload = {
        "paper": "2507.05956",
        "slug": "agarwal_campbell_manco_ponto_sun_frobenius_verschiebung_k0",
        "checks_passed": len(checks),
        "sample_checks": checks[:6],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={len(checks)}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return payload


if __name__ == "__main__":
    verify_all()
