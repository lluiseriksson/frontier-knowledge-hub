"""Exact-Q verifier for arXiv:2612.10952 (Maximizing absolute subdeterminants & Moore-Penrose inverses)."""
import hashlib
import itertools
import json
from fractions import Fraction


def matmul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    m, k, n = len(a), len(a[0]), len(b[0])
    return [[sum(a[i][t] * b[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def transpose(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


def det_exact(m: list[list[Fraction]]) -> Fraction:
    n = len(m)
    a = [row[:] for row in m]
    sign = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if a[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            sign = -sign
        pv = a[col][col]
        for r in range(col + 1, n):
            fac = a[r][col] / pv
            for c in range(col, n):
                a[r][c] -= fac * a[col][c]
    out = sign
    for i in range(n):
        out *= a[i][i]
    return out


def inv_exact(m: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(m)
    aug = [m[i][:] + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), None)
        assert piv is not None
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        aug[col] = [x / pv for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def main() -> None:
    checks = 0

    # 1. Exact rank-r factorization C = F * G^T (3x2 * 2x4 -> 3x4, rank 2)
    f_mat = [
        [Fraction(1), Fraction(0)],
        [Fraction(2), Fraction(1)],
        [Fraction(-1), Fraction(3)],
    ]
    g_mat = [
        [Fraction(1), Fraction(2)],
        [Fraction(0), Fraction(1)],
        [Fraction(3), Fraction(-1)],
        [Fraction(1), Fraction(1)],
    ]
    c_mat = matmul(f_mat, transpose(g_mat))
    ff = matmul(f_mat, transpose(f_mat))
    gg = matmul(g_mat, transpose(g_mat))

    # Verify thm:sr: det(C[S,T])^2 == det((FF^T)[S,S]) * det((GG^T)[T,T]) across all 2x2 minors
    for s in itertools.combinations(range(3), 2):
        ff_s = [[ff[i][j] for j in s] for i in s]
        det_ff_s = det_exact(ff_s)
        for t in itertools.combinations(range(4), 2):
            c_st = [[c_mat[i][j] for j in t] for i in s]
            gg_t = [[gg[i][j] for j in t] for i in t]
            d_c = det_exact(c_st)
            d_gg = det_exact(gg_t)
            assert d_c * d_c == det_ff_s * d_gg
            checks += 1

            # Verify rbyrsol: invertible minor A[S, T] -> sparse reflexive inverse H[T, S] = (A[S,T])^{-1}
            if d_c != 0:
                inv_st = inv_exact(c_st)
                h_mat = [[Fraction(0)] * 3 for _ in range(4)]
                for ii, ti in enumerate(t):
                    for jj, sj in enumerate(s):
                        h_mat[ti][sj] = inv_st[ii][jj]
                nnz = sum(1 for row in h_mat for v in row if v != 0)
                assert nnz <= 4
                aha = matmul(matmul(c_mat, h_mat), c_mat)
                hah = matmul(matmul(h_mat, c_mat), h_mat)
                assert aha == c_mat
                assert hah == h_mat
                checks += 3

    # 2. Verify exact Moore-Penrose pseudoinverse A^+ = G (G^T G)^{-1} (F^T F)^{-1} F^T satisfies P1..P4
    ftf_inv = inv_exact(matmul(transpose(f_mat), f_mat))
    gtg_inv = inv_exact(matmul(transpose(g_mat), g_mat))
    mp = matmul(matmul(g_mat, gtg_inv), matmul(ftf_inv, transpose(f_mat)))
    ch = matmul(c_mat, mp)
    hc = matmul(mp, c_mat)
    assert matmul(ch, c_mat) == c_mat
    assert matmul(hc, mp) == mp
    assert ch == transpose(ch)
    assert hc == transpose(hc)
    checks += 4

    summary = {"paper": "arXiv:2612.10952", "checks": checks}
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
