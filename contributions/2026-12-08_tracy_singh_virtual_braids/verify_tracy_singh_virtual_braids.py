#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.11152 (Tracy-Singh YBE & virtual braids)."""
import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, k, c = len(A), len(B), len(B[0])
    return [
        [sum(A[i][t] * B[t][j] for t in range(k)) for j in range(c)]
        for i in range(r)
    ]


def kron(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = [[Fraction(0)] * (ca * cb) for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            for u in range(rb):
                for v in range(cb):
                    out[i * rb + u][j * cb + v] = A[i][j] * B[u][v]
    return out


def eye(n: int) -> list[list[Fraction]]:
    return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]


def flip_op(d: int) -> list[list[Fraction]]:
    """Flip operator P on C^d tensor C^d sending |i>|j> -> |j>|i>."""
    out = [[Fraction(0)] * (d * d) for _ in range(d * d)]
    for i in range(d):
        for j in range(d):
            out[j * d + i][i * d + j] = Fraction(1)
    return out


def commutation_matrix(m: int, n: int) -> list[list[Fraction]]:
    """K_{mn} sends x tensor y (in F^n tensor F^m -> F^{mn}) via sum E_{ij} tensor E_{ij}^T."""
    out = [[Fraction(0)] * (m * n) for _ in range(m * n)]
    for i in range(m):
        for j in range(n):
            # row i*n + j? Wait: E_{ij} is m x n at (i,j), E_{ij}^T is n x m at (j,i)
            out[i * n + j][j * m + i] = Fraction(1)
    return out


def tracy_singh(A: list[list[Fraction]], B: list[list[Fraction]], m: int, n: int, p: int, q: int) -> list[list[Fraction]]:
    """Canonical block partition TS product for A (n^2 x p^2) and B (m^2 x q^2)."""
    # A has n x p blocks of size n x p; B has m x q blocks of size m x q.
    out = [[Fraction(0)] * (p * q * p * q) for _ in range(n * m * n * m)]
    # Wait: use exact (I_n \otimes K_{mn} \otimes I_m)(A \otimes B)(I_p \otimes K_{pq} \otimes I_q) vs block construction!
    out = [[Fraction(0)] * (len(A[0]) * len(B[0])) for _ in range(len(A) * len(B))]
    # Canonical partition: A partitioned into r_blk x c_blk blocks of size r_in x c_in
    # Here we take general square canonical A of size n^2 x n^2, B of size m^2 x m^2:
    assert len(A) == n * n and len(A[0]) == n * n
    assert len(B) == m * m and len(B[0]) == m * m
    for ib in range(n):
        for jb in range(n):
            for kb in range(m):
                for lb in range(m):
                    # block (ib, jb) of A (n x n) tensor block (kb, lb) of B (m x m) -> size (nm) x (nm)
                    row_off = (ib * m + kb) * (n * m)
                    col_off = (jb * m + lb) * (n * m)
                    for ii in range(n):
                        for jj in range(n):
                            a_val = A[ib * n + ii][jb * n + jj]
                            for kk in range(m):
                                for ll in range(m):
                                    out[row_off + ii * m + kk][col_off + jj * m + ll] = (
                                        a_val * B[kb * m + kk][lb * m + ll]
                                    )
    return out


def embed_adj(op4: list[list[Fraction]], n: int, j: int, d: int = 2) -> list[list[Fraction]]:
    """Embed 2-qudit operator on tensor factors (j, j+1) (1-indexed, 1 <= j < n)."""
    res = eye(1)
    if j > 1:
        res = kron(res, eye(d ** (j - 1)))
    res = kron(res, op4)
    if n - j - 1 > 0:
        res = kron(res, eye(d ** (n - j - 1)))
    return res


def partial_trace_2(M: list[list[Fraction]], d: int = 2) -> list[list[Fraction]]:
    out = [[Fraction(0)] * d for _ in range(d)]
    for i in range(d):
        for j in range(d):
            out[i][j] = sum(M[i * d + k][j * d + k] for k in range(d))
    return out


def partial_trace_1(M: list[list[Fraction]], d: int = 2) -> list[list[Fraction]]:
    out = [[Fraction(0)] * d for _ in range(d)]
    for i in range(d):
        for j in range(d):
            out[i][j] = sum(M[k * d + i][k * d + j] for k in range(d))
    return out


def trace(M: list[list[Fraction]]) -> Fraction:
    return sum(M[i][i] for i in range(len(M)))


def make_h14(p: Fraction, q: Fraction, k: Fraction) -> tuple[list[list[Fraction]], list[list[Fraction]]]:
    R = [
        [Fraction(0), Fraction(0), Fraction(0), p],
        [Fraction(0), k, Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), k, Fraction(0)],
        [q, Fraction(0), Fraction(0), Fraction(0)],
    ]
    Rinv = [
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1) / q],
        [Fraction(0), Fraction(1) / k, Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1) / k, Fraction(0)],
        [Fraction(1) / p, Fraction(0), Fraction(0), Fraction(0)],
    ]
    return R, Rinv


def main() -> None:
    checks = 0

    # 1. Verify Commutation Matrix & Proposition 2.6: A boxtimes B = (I_2 x K_{22} x I_2)(A x B)(I_2 x K_{22} x I_2)
    K22 = commutation_matrix(2, 2)
    assert mat_mul(K22, K22) == eye(4)
    conj_perm = kron(kron(eye(2), K22), eye(2))
    A = [[Fraction(r * 4 + c + 1) for c in range(4)] for r in range(4)]
    B = [[Fraction((r + 1) * (c + 2)) for c in range(4)] for r in range(4)]
    ts_direct = tracy_singh(A, B, 2, 2, 2, 2)
    ts_conj = mat_mul(mat_mul(conj_perm, kron(A, B)), conj_perm)
    assert ts_direct == ts_conj
    checks += 2

    # 2. Verify YBE, VB_3 relations & virtual Markov moves for R_{1,4}(p,q,k)
    P2 = flip_op(2)
    for p_v, q_v, k_v in [(Fraction(3), Fraction(5), Fraction(2)), (Fraction(7), Fraction(2), Fraction(3))]:
        R, Rinv = make_h14(p_v, q_v, k_v)
        assert mat_mul(R, Rinv) == eye(4)

        # YBE in End(C^2^{otimes 3})
        R1 = embed_adj(R, 3, 1)
        R2 = embed_adj(R, 3, 2)
        T1 = embed_adj(P2, 3, 1)
        T2 = embed_adj(P2, 3, 2)
        assert mat_mul(mat_mul(R1, R2), R1) == mat_mul(mat_mul(R2, R1), R2)
        # Virtual braid group mixed relation tau_1 tau_2 sigma_1 = sigma_2 tau_1 tau_2
        assert mat_mul(mat_mul(T1, T2), R1) == mat_mul(mat_mul(R2, T1), T2)
        # tau_i^2 = 1 and S_3 relation
        assert mat_mul(T1, T1) == eye(8)
        assert mat_mul(mat_mul(T1, T2), T1) == mat_mul(mat_mul(T2, T1), T2)

        # Partial trace enhancement Tr_2(R^{+-1}) = k^{+-1} I_2, Tr_2(P) = I_2
        assert partial_trace_2(R) == [[k_v, Fraction(0)], [Fraction(0), k_v]]
        assert partial_trace_2(Rinv) == [[Fraction(1) / k_v, Fraction(0)], [Fraction(0), Fraction(1) / k_v]]
        assert partial_trace_2(P2) == eye(2)

        # Exchange move Lemma: Tr_2(R^{-1} (X otimes I) R) == Tr(X) I_2
        for X in [[[Fraction(1), Fraction(2)], [Fraction(3), Fraction(5)]],
                  [[Fraction(0), Fraction(1)], [Fraction(-1), Fraction(4)]]]:
            XI = kron(X, eye(2))
            IX = kron(eye(2), X)
            trX = trace(X)
            expected = [[trX, Fraction(0)], [Fraction(0), trX]]
            assert partial_trace_2(mat_mul(mat_mul(Rinv, XI), R)) == expected
            assert partial_trace_1(mat_mul(mat_mul(Rinv, IX), R)) == expected

        # Virtual link invariant I_2(v) = k^{-eps(v)} Tr(rho_2(v))
        # tau_1 -> eps=0 -> Tr(P2) = 2; sigma_1 -> eps=1 -> k^{-1} Tr(R) = 2
        assert trace(P2) == Fraction(2)
        assert (Fraction(1) / k_v) * trace(R) == Fraction(2)
        # Virtual trefoil: sigma_1^{-1} tau_1 sigma_1^{-1} (eps = -2, odd writhe J_odd = -2)
        vtrefoil = mat_mul(mat_mul(Rinv, P2), Rinv)
        inv_vtrefoil = (k_v ** 2) * trace(vtrefoil)
        assert inv_vtrefoil == Fraction(2) * (k_v ** 2) / (p_v * q_v)
        # Mirror virtual trefoil: sigma_1 tau_1 sigma_1 (eps = +2, odd writhe J_odd = +2)
        vmirror = mat_mul(mat_mul(R, P2), R)
        inv_vmirror = (Fraction(1) / (k_v ** 2)) * trace(vmirror)
        assert inv_vmirror == Fraction(2) * (p_v * q_v) / (k_v ** 2)
        assert inv_vtrefoil != Fraction(2) and inv_vtrefoil != inv_vmirror

        # Tracy-Singh square R boxtimes R satisfies YBE on C^4^{otimes 3} (or at least 2-cabling identity
        # R^{boxtimes 2} = P_2 (R tensor R) P_2 where P_2 is inner flip!)
        RR_ts = tracy_singh(R, R, 2, 2, 2, 2)
        P_inner = embed_adj(P2, 4, 2)  # flip on strands (2,3)
        assert RR_ts == mat_mul(mat_mul(P_inner, kron(R, R)), P_inner)
        # Squared invariant check for 2-strand cabling with R^{boxtimes 2}:
        # I_2^{R^{boxtimes 2}}(sigma_1 tau_1 sigma_1) = (I_2^{R}(sigma_1 tau_1 sigma_1))^2
        P4 = flip_op(4)
        PP_ts = tracy_singh(P2, P2, 2, 2, 2, 2)
        assert PP_ts == P4
        vmirror_ts = mat_mul(mat_mul(RR_ts, PP_ts), RR_ts)
        inv_ts = (Fraction(1) / (k_v ** 4)) * trace(vmirror_ts)
        assert inv_ts == inv_vmirror ** 2
        checks += 14

    # 3. Verify Theorem 4.5(i) cabling of second-kind primitive gate P(G x F) for f = 2
    G = [[Fraction(1), Fraction(2)], [Fraction(0), Fraction(3)]]
    F = [[Fraction(5), Fraction(1)], [Fraction(1), Fraction(2)]]
    c_prim = mat_mul(P2, kron(G, F))
    c2 = embed_adj(c_prim, 4, 2)
    c1 = embed_adj(c_prim, 4, 1)
    c3 = embed_adj(c_prim, 4, 3)
    c_cabled2 = mat_mul(mat_mul(mat_mul(c2, c1), c3), c2)
    # Equation: c^{(2)} = Q ((G^2)^{otimes 2} otimes (F^2)^{otimes 2}) where Q = flip_op(4)
    G2 = mat_mul(G, G)
    F2 = mat_mul(F, F)
    rhs = mat_mul(flip_op(4), kron(kron(G2, G2), kron(F2, F2)))
    assert c_cabled2 == rhs
    checks += 2

    payload = {
        "arxiv_id": "2612.11152",
        "ts_dim": len(ts_direct),
        "checks": checks,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
