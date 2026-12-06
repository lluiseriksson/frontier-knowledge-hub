import hashlib
import json
from fractions import Fraction


def rank_frac(mat):
    if not mat or not mat[0]:
        return 0
    rows, cols = len(mat), len(mat[0])
    A = [[Fraction(mat[i][j]) for j in range(cols)] for i in range(rows)]
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        for i in range(r + 1, rows):
            if A[i][c] != 0:
                fac = A[i][c] / pv
                for j in range(c, cols):
                    A[i][j] -= fac * A[r][j]
        r += 1
    return r


def trace_gram(n, mult):
    """Principal trace form T(e_a, e_b) = Tr(L_{e_a * e_b}) = sum_{r,s} mult[a][b][r]*mult[r][s][s]."""
    G = [[Fraction(0)] * n for _ in range(n)]
    tr_L = [sum(mult[r][s][s] for s in range(n)) for r in range(n)]
    for a in range(n):
        for b in range(n):
            G[a][b] = sum(mult[a][b][r] * tr_L[r] for r in range(n))
    return G


def verify_deformation_incidence():
    checks = 0

    # 1. Separable Q x Q vs non-separable Q[t]/(t^2) in V^{2,1}, dim n=2:
    # Check all n^4 = 16 quadratic associativity equations, trace discriminant, and HH^2 dimension!
    mult_sep = [
        [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]],
        [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(1)]],
    ]
    mult_nil = [
        [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]],
        [[Fraction(0), Fraction(1)], [Fraction(0), Fraction(0)]],
    ]
    for is_sep, mult in ((True, mult_sep), (False, mult_nil)):
        # n^4 = 16 associativity equations sum_r (m[i,j,r]*m[r,k,l] - m[j,k,r]*m[i,r,l]) == 0
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    for l in range(2):
                        lhs = sum(mult[i][j][r] * mult[r][k][l] for r in range(2))
                        rhs = sum(mult[j][k][r] * mult[i][r][l] for r in range(2))
                        assert lhs == rhs
        checks += 16
        G = trace_gram(2, mult)
        rk_G = rank_frac(G)
        if is_sep:
            assert rk_G == 2  # Non-degenerate -> separable open locus U_Alg
        else:
            assert rk_G < 2   # Degenerate trace form
        checks += 1

        # Build HH coboundary d1: C^1(4) -> C^2(8) and cocycle d2: C^2(8) -> C^3(16)
        # C^1 = Hom(V, V) indexed (a, b) -> 2*a + b in 0..3
        # d1(f)(i, j) = i*f(j) - f(i*j) + f(i)*j, coords l in 0..1
        d1 = [[Fraction(0)] * 4 for _ in range(8)]
        for i in range(2):
            for j in range(2):
                for l in range(2):
                    row = (i * 2 + j) * 2 + l
                    for a in range(2):
                        for b in range(2):
                            col = a * 2 + b
                            # term i*f(j) when a==j
                            if a == j:
                                d1[row][col] += mult[i][b][l]
                            # term -f(i*j) when b==l
                            if b == l:
                                d1[row][col] -= mult[i][j][a]
                            # term f(i)*j when a==i
                            if a == i:
                                d1[row][col] += mult[b][j][l]
        # d2(g)(i, j, k) = i*g(j,k) - g(i*j,k) + g(i, j*k) - g(i,j)*k
        d2 = [[Fraction(0)] * 8 for _ in range(16)]
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    for l in range(2):
                        row = ((i * 2 + j) * 2 + k) * 2 + l
                        for p in range(2):
                            for q in range(2):
                                for r in range(2):
                                    col = (p * 2 + q) * 2 + r
                                    if p == j and q == k:
                                        d2[row][col] += mult[i][r][l]
                                    if q == k and r == l:
                                        d2[row][col] -= mult[i][j][p]
                                    if p == i and r == l:
                                        d2[row][col] += mult[j][k][q]
                                    if p == i and q == j:
                                        d2[row][col] -= mult[r][k][l]
        # Verify d2 * d1 == 0
        for row in range(16):
            for col in range(4):
                assert sum(d2[row][m] * d1[m][col] for m in range(8)) == 0
        rk1 = rank_frac(d1)
        rk2 = rank_frac(d2)
        dim_hh2 = (8 - rk2) - rk1
        if is_sep:
            assert dim_hh2 == 0  # Rigid separable locus!
        else:
            assert dim_hh2 > 0   # Deforms: t^2 = eps!
        checks += 2

    # 2. Semisimple Lie algebra sl_2(Q) (n=3): check Jacobi = 0, Killing non-degeneracy (rk=3),
    # and Whitehead rigidity dim H^2_CE(sl_2, sl_2) = 0!
    # Basis e_0 = h, e_1 = e, e_2 = f: [h,e]=2e, [h,f]=-2f, [e,f]=h
    lie = [[[Fraction(0)] * 3 for _ in range(3)] for _ in range(3)]
    lie[0][1][1] = Fraction(2); lie[1][0][1] = Fraction(-2)
    lie[0][2][2] = Fraction(-2); lie[2][0][2] = Fraction(2)
    lie[1][2][0] = Fraction(1); lie[2][1][0] = Fraction(-1)
    # Right Leibniz quadrics (which include Lie Jacobi identity):
    # (x y) z - (x z) y - x (y z) == 0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                for l in range(3):
                    t1 = sum(lie[i][j][r] * lie[r][k][l] for r in range(3))
                    t2 = sum(lie[i][k][r] * lie[r][j][l] for r in range(3))
                    t3 = sum(lie[j][k][r] * lie[i][r][l] for r in range(3))
                    assert t1 - t2 - t3 == 0
    # Killing form kappa(a, b) = sum_{r, s} lie[a][r][s] * lie[b][s][r] (non-degenerate, rk=3)
    K_form = [
        [sum(lie[a][r][s] * lie[b][s][r] for r in range(3) for s in range(3)) for b in range(3)]
        for a in range(3)
    ]
    assert rank_frac(K_form) == 3

    # Alternating CE 2-cochains C^2_CE = Hom(Lambda^2 V, V) has dim 3 * 3 = 9, basis pairs (0,1), (0,2), (1,2)
    pairs2 = [(0, 1), (0, 2), (1, 2)]
    d1_ce = [[Fraction(0)] * 9 for _ in range(9)]
    for pi, (u, v) in enumerate(pairs2):
        for l in range(3):
            row = pi * 3 + l
            for a in range(3):
                for b in range(3):
                    col = a * 3 + b
                    # d(f)(u,v) = [u, f(v)] - [v, f(u)] - f([u, v])
                    if a == v:
                        d1_ce[row][col] += lie[u][b][l]
                    if a == u:
                        d1_ce[row][col] -= lie[v][b][l]
                    d1_ce[row][col] -= lie[u][v][a] if b == l else Fraction(0)
    # Triple (0, 1, 2): 3 rows for CE 3-cocycle condition
    d2_ce = [[Fraction(0)] * 9 for _ in range(3)]
    for l in range(3):
        for pi, (a, b) in enumerate(pairs2):
            for r in range(3):
                col = pi * 3 + r
                # sum cyclic [e_0, c(e_1, e_2)] - c([e_0, e_1], e_2)
                for x, y, z, sgn in [(0, 1, 2, 1), (1, 2, 0, 1), (2, 0, 1, 1)]:
                    # term sgn * [x, c(y,z)] -> sign of (y,z) in pairs2:
                    if (y, z) == (a, b):
                        d2_ce[l][col] += sgn * lie[x][r][l]
                    elif (z, y) == (a, b):
                        d2_ce[l][col] -= sgn * lie[x][r][l]
                    # term -c([x, y], z): [x, y] = sum_m lie[x][y][m] e_m
                    for m in range(3):
                        c_xy_m = lie[x][y][m]
                        if c_xy_m != 0:
                            if (m, z) == (a, b) and r == l:
                                d2_ce[l][col] -= sgn * c_xy_m
                            elif (z, m) == (a, b) and r == l:
                                d2_ce[l][col] += sgn * c_xy_m
    rk1_ce = rank_frac(d1_ce)
    rk2_ce = rank_frac(d2_ce)
    assert rk1_ce + rk2_ce == 9  # dim H^2_CE(sl_2, sl_2) = (9 - rk2_ce) - rk1_ce == 0!
    checks += 3
    return checks


def main():
    total = verify_deformation_incidence()
    payload = {"cycle": 989, "arxiv": "2511.17169", "checks": total}
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED: {total}")
    print(f"CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
