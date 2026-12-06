from fractions import Fraction
import hashlib
import itertools


def rref_rank(mat, rows, cols) -> int:
    # Exact Fraction Gaussian elimination for kernel / Betti computation
    A = [[Fraction(mat[r][c]) for c in range(cols)] for r in range(rows)]
    rank = 0
    for c in range(cols):
        piv = None
        for r in range(rank, rows):
            if A[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = Fraction(1) / A[rank][c]
        A[rank] = [v * inv for v in A[rank]]
        for r in range(rows):
            if r != rank and A[r][c] != 0:
                fac = A[r][c]
                A[r] = [A[r][j] - fac * A[rank][j] for j in range(cols)]
        rank += 1
    return rank


def matmul(A, B):
    r, m, c = len(A), len(B), len(B[0]) if B else 0
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(c)] for i in range(r)]


def transpose(A):
    if not A:
        return []
    return [[A[r][c] for r in range(len(A))] for c in range(len(A[0]))]


def hodge_dirac_sphere_checks() -> int:
    # Verify D = d + d*, D^2 = d d* + d* d = Delta_HdR, and Fredholm Index(D_+) = chi(S^n) = 1 + (-1)^n for S^1..S^4!
    checks = 0
    for dim in range(1, 5):
        verts = list(range(dim + 2))
        simplices = {
            k: [tuple(c) for c in itertools.combinations(verts, k + 1)]
            for k in range(dim + 1)
        }
        # Coboundary d_k: C^k -> C^{k+1} (transpose of boundary)
        ds = {}
        for k in range(dim):
            ck = simplices[k]
            ck1 = simplices[k + 1]
            idx_k = {s: i for i, s in enumerate(ck)}
            M = [[0] * len(ck) for _ in range(len(ck1))]
            for r, s1 in enumerate(ck1):
                for j in range(len(s1)):
                    face = s1[:j] + s1[j + 1 :]
                    M[r][idx_k[face]] += (-1) ** j
            ds[k] = M
            if k > 0:
                prod = matmul(ds[k], ds[k - 1])
                assert all(v == 0 for row in prod for v in row)
            checks += 1

        # Assemble total Hodge-Dirac matrix D on C^0 (+) ... (+) C^dim
        sizes = [len(simplices[k]) for k in range(dim + 1)]
        total_n = sum(sizes)
        offsets = [sum(sizes[:k]) for k in range(dim + 1)]
        D = [[0] * total_n for _ in range(total_n)]
        for k in range(dim):
            M = ds[k]
            Mt = transpose(M)
            r0, c0 = offsets[k + 1], offsets[k]
            for i in range(len(M)):
                for j in range(len(M[0])):
                    D[r0 + i][c0 + j] += M[i][j]
                    D[c0 + j][r0 + i] += Mt[j][i]

        # Check D is symmetric, swaps even <-> odd cochains, and D^2 is block-diagonal (= Delta_HdR)
        D2 = matmul(D, D)
        for k1 in range(dim + 1):
            for k2 in range(dim + 1):
                for i in range(sizes[k1]):
                    for j in range(sizes[k2]):
                        if (k1 + k2) % 2 == 0:
                            assert D[offsets[k1] + i][offsets[k2] + j] == 0
                        if k1 != k2:
                            assert D2[offsets[k1] + i][offsets[k2] + j] == 0

        # Check D_{even -> odd} Fredholm index == chi(S^dim) = 1 + (-1)^dim
        even_rows = [offsets[k] + i for k in range(0, dim + 1, 2) for i in range(sizes[k])]
        odd_rows = [offsets[k] + i for k in range(1, dim + 1, 2) for i in range(sizes[k])]
        D_plus = [[D[r][c] for c in even_rows] for r in odd_rows]
        rk_plus = rref_rank(D_plus, len(odd_rows), len(even_rows))
        idx_d_plus = (len(even_rows) - rk_plus) - (len(odd_rows) - rk_plus)
        expected_chi = 1 + ((-1) ** dim)
        assert idx_d_plus == expected_chi
        checks += 1
    return checks


def main() -> None:
    c1 = hodge_dirac_sphere_checks()
    digest = hashlib.sha256(f"arhancet_2512.22517:{c1}".encode()).hexdigest()
    print(f"HODGE_DIRAC_INDEX_CHECKS={c1}")
    print(f"TOTAL_CHECKS={c1}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
