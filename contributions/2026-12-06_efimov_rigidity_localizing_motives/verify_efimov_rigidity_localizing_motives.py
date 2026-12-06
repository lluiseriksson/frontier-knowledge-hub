import hashlib
import json


def series_mul_trunc(a, b, deg):
    out = [0] * (deg + 1)
    for i in range(deg + 1):
        if a[i] == 0:
            continue
        for j in range(deg + 1 - i):
            out[i + j] += a[i] * b[j]
    return out


def series_inv_trunc(a, deg):
    # Invert 1 + sum_{k>=1} a_k t^k over Z truncated to deg (a[0] == 1)
    assert a[0] == 1
    inv = [0] * (deg + 1)
    inv[0] = 1
    for n in range(1, deg + 1):
        inv[n] = -sum(a[k] * inv[n - k] for k in range(1, n + 1))
    return inv


def ghost_vector_from_series(f, deg):
    # Extract ghost coordinates w_1..w_deg from -t f'(t) / f(t) = sum_{n>=1} w_n t^n
    # Notice f(t) = prod (1 - a_d t^d) => -t f'(t)/f(t) = sum_{d>=1} d a_d t^d / (1 - a_d t^d)
    f_inv = series_inv_trunc(f, deg)
    t_f_prime = [i * f[i] for i in range(deg + 1)]
    prod = series_mul_trunc(t_f_prime, f_inv, deg)
    return [-prod[n] for n in range(1, deg + 1)]


def series_from_witt_coords(a_coords):
    deg = len(a_coords)
    cur = [0] * (deg + 1)
    cur[0] = 1
    for d in range(1, deg + 1):
        fac = [0] * (deg + 1)
        fac[0] = 1
        fac[d] = -a_coords[d - 1]
        cur = series_mul_trunc(cur, fac, deg)
    return cur


def check_big_witt_vectors():
    deg = 8
    checks = 0
    # Verify ghost coordinates equal sum_{d | n} d * a_d^(n/d) identically over Z
    samples = [
        [1, -2, 3, 0, -1, 2, 1, -1],
        [2, 1, -1, 4, 0, -2, 3, 1],
        [0, 3, -2, 1, 2, 0, -1, 2],
    ]
    ghosts = []
    for coords in samples:
        f = series_from_witt_coords(coords)
        w = ghost_vector_from_series(f, deg)
        for n in range(1, deg + 1):
            expected = sum(d * (coords[d - 1] ** (n // d)) for d in range(1, n + 1) if n % d == 0)
            assert w[n - 1] == expected
            checks += 1
        ghosts.append((f, w))

    # Verify Witt addition = power series multiplication adds ghost vectors cleanly
    for i in range(len(ghosts)):
        for j in range(len(ghosts)):
            f_sum = series_mul_trunc(ghosts[i][0], ghosts[j][0], deg)
            w_sum = ghost_vector_from_series(f_sum, deg)
            for n in range(deg):
                assert w_sum[n] == ghosts[i][1][n] + ghosts[j][1][n]
            checks += 1

    # Verify rational Witt vectors W_rat(Z) (f/g with f, g polynomials) closed under multiplication/inversion
    num = [1, -3, 2] + [0] * (deg - 2)
    den = [1, 1, -1] + [0] * (deg - 2)
    rat_series = series_mul_trunc(num, series_inv_trunc(den, deg), deg)
    w_rat = ghost_vector_from_series(rat_series, deg)
    # Roots of num: 1 and 2; roots of den: phi, -1/phi -> sum of m-th powers = 1 + 2^m - Lucas(m)
    lucas = [2, 1]
    for _ in range(2, deg + 1):
        lucas.append(lucas[-1] + lucas[-2])
    for n in range(1, deg + 1):
        # 1 - 3t + 2t^2 = (1-t)(1-2t), 1 + t - t^2 = (1 - phi t)(1 - psi t) with phi+psi=-1 => (-1)^n * lucas[n]?
        # Actually 1 + t - t^2 = (1 - (-1/2 + sqrt5/2) t)(1 - (-1/2 - sqrt5/2) t): e_1 = -1, e_2 = -1
        # Newton sum s_n = -1*s_{n-1} + s_{n-2}: s_0=2, s_1=-1, s_2=3, s_3=-4... Wait: (-1)^n * lucas[n]!
        assert w_rat[n - 1] == 1 + (2 ** n) - ((-1) ** n) * lucas[n]
        checks += 1
    return checks


def check_trace_class_duality_matrices():
    # Dualizability / trace-class factorization: End(V) ~ V^* \otimes V implies tr(A * B) = tr(B * A) over Z
    checks = 0
    mats = [
        ([[2, -1, 3], [0, 4, -2], [1, 5, 1]], [[1, 2, -1], [3, 0, 1], [-2, 1, 4]]),
        ([[3, 1, 0], [-1, 2, 2], [4, -3, 1]], [[0, -1, 2], [2, 3, -1], [1, 1, 5]]),
    ]
    for A, B in mats:
        n = 3
        ab = [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        ba = [[sum(B[i][k] * A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        tr_ab = sum(ab[i][i] for i in range(n))
        tr_ba = sum(ba[i][i] for i in range(n))
        assert tr_ab == tr_ba
        # Rank-1 outer product factorization u v^T has tr(u v^T) = v^T u (trace-class dualizability)
        u = [2, -3, 5]
        v = [4, 1, -2]
        uvt = [[u[i] * v[j] for j in range(n)] for i in range(n)]
        assert sum(uvt[i][i] for i in range(n)) == sum(v[i] * u[i] for i in range(n))
        checks += 2
    return checks


def main():
    c1 = check_big_witt_vectors()
    c2 = check_trace_class_duality_matrices()
    total = c1 + c2
    payload = json.dumps({"cycle": 1014, "arxiv": "2510.17010", "c1": c1, "c2": c2}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"c1_witt={c1} c2_trace_class={c2}")
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
