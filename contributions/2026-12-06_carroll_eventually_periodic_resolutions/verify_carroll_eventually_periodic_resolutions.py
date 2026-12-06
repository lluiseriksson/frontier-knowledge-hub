import hashlib
import json


def poly_add(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) + v
        if nv:
            res[k] = nv
        else:
            res.pop(k, None)
    return res


def poly_mul(a, b):
    res = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            k = (i1 + i2, j1 + j2)
            nv = res.get(k, 0) + v1 * v2
            if nv:
                res[k] = nv
            else:
                res.pop(k, None)
    return res


def poly_mat_mul(A, B):
    n = len(A)
    out = [[{} for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            acc = {}
            for k in range(n):
                acc = poly_add(acc, poly_mul(A[i][k], B[k][j]))
            out[i][j] = acc
    return out


def check_polynomial_matrix_factorizations():
    # Exact bivariate polynomial matrix factorizations A*B = B*A = (u^m - v^m) * I_m over Z[u, v]
    u = {(1, 0): 1}
    v = {(0, 1): 1}
    neg_v = {(0, 1): -1}
    zero = {}
    checks = 0

    for m in (2, 3, 4):
        # Cyclic companion-style factor A: A[i][i] = u, A[i][(i+1)%m] = -v
        A = [[zero for _ in range(m)] for _ in range(m)]
        for i in range(m):
            A[i][i] = u
            A[i][(i + 1) % m] = neg_v

        # B[i][(i+d)%m] = u^(m - 1 - d) * v^d  for 0 <= d < m
        # Check: (A B)[i][j]: A[i][i]*B[i][j] + A[i][(i+1)%m]*B[(i+1)%m][j]
        #Wait: row i * col (i+d): u*(u^(m-1-d) v^d) - v*(u^(m-1-(d-1)) v^(d-1)) = 0 for d>0, and u^m - v^m for d=0!
        B = [[zero for _ in range(m)] for _ in range(m)]
        for i in range(m):
            for d in range(m):
                j = (i + d) % m
                B[i][j] = {(m - 1 - d, d): 1}

        AB = poly_mat_mul(A, B)
        BA = poly_mat_mul(B, A)
        target = {(m, 0): 1, (0, m): -1}  # u^m - v^m
        for i in range(m):
            for j in range(m):
                expected = target if i == j else zero
                assert AB[i][j] == expected
                assert BA[i][j] == expected
                checks += 1
    return checks


def rank_mod_p(mat, p):
    rows = len(mat)
    cols = len(mat[0])
    m = [[mat[r][c] % p for c in range(cols)] for r in range(rows)]
    r_idx = 0
    for c in range(cols):
        piv = None
        for r in range(r_idx, rows):
            if m[r][c] % p != 0:
                piv = r
                break
        if piv is None:
            continue
        m[r_idx], m[piv] = m[piv], m[r_idx]
        inv = pow(m[r_idx][c], p - 2, p)
        for r in range(r_idx + 1, rows):
            fac = (m[r][c] * inv) % p
            if fac:
                for cc in range(c, cols):
                    m[r][cc] = (m[r][cc] - fac * m[r_idx][cc]) % p
        r_idx += 1
    return r_idx


def check_exactness_mod_hypersurface():
    # Evaluate 2x2 and 3x3 matrix factorizations at (u, v) with u^m == v^m mod p (nonzero point),
    # verifying A*B == 0, B*A == 0, and rank(A) + rank(B) == m (exact periodic complex).
    checks = 0
    for p in (5, 7):
        for m in (2, 3):
            for u_val in range(1, p):
                for v_val in range(1, p):
                    if (pow(u_val, m, p) - pow(v_val, m, p)) % p == 0:
                        A = [[0] * m for _ in range(m)]
                        B = [[0] * m for _ in range(m)]
                        for i in range(m):
                            A[i][i] = u_val % p
                            A[i][(i + 1) % m] = (-v_val) % p
                            for d in range(m):
                                B[i][(i + d) % m] = (pow(u_val, m - 1 - d, p) * pow(v_val, d, p)) % p
                        ab = [[sum(A[i][k] * B[k][j] for k in range(m)) % p for j in range(m)] for i in range(m)]
                        ba = [[sum(B[i][k] * A[k][j] for k in range(m)) % p for j in range(m)] for i in range(m)]
                        for i in range(m):
                            for j in range(m):
                                assert ab[i][j] == 0
                                assert ba[i][j] == 0
                        ra = rank_mod_p(A, p)
                        rb = rank_mod_p(B, p)
                        assert ra + rb == m
                        checks += 1
    return checks


def check_group_ring_talelli_periodicity():
    # Integral group ring Z[C_q] resolution: (g - 1) and norm N = 1 + g + ... + g^(q-1)
    # form a 2-periodic exact complex of free Z[C_q]-modules, matching Eisenbud / Carroll thresholds.
    checks = 0
    for q in (2, 3, 5, 7):
        # Circulant matrices of (g - 1) and N in regular representation of Z[C_q]
        g_minus_1 = [[0] * q for _ in range(q)]
        norm_mat = [[1] * q for _ in range(q)]
        for i in range(q):
            g_minus_1[i][i] = -1
            g_minus_1[(i + 1) % q][i] = 1
        prod1 = [[sum(g_minus_1[i][k] * norm_mat[k][j] for k in range(q)) for j in range(q)] for i in range(q)]
        prod2 = [[sum(norm_mat[i][k] * g_minus_1[k][j] for k in range(q)) for j in range(q)] for i in range(q)]
        for i in range(q):
            for j in range(q):
                assert prod1[i][j] == 0
                assert prod2[i][j] == 0
        # Over F_p where gcd(p, q) == 1 vs p | q, check exactness over Q (via rank mod large prime 101)
        r1 = rank_mod_p(g_minus_1, 101)
        r2 = rank_mod_p(norm_mat, 101)
        assert r1 == q - 1 and r2 == 1 and r1 + r2 == q
        checks += 1
    return checks


def main():
    c1 = check_polynomial_matrix_factorizations()
    c2 = check_exactness_mod_hypersurface()
    c3 = check_group_ring_talelli_periodicity()
    total = c1 + c2 + c3
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3, "total": total}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"c1_poly_mat_fact={c1}")
    print(f"c2_hypersurface_exact={c2}")
    print(f"c3_group_ring_norm={c3}")
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
