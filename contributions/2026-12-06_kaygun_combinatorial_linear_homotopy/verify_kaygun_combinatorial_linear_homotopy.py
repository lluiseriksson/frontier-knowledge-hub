import hashlib
import json


def matmul_int(A, B):
    rows, inner, cols = len(A), len(B), len(B[0])
    return [
        [sum(A[r][k] * B[k][c] for k in range(inner)) for c in range(cols)]
        for r in range(rows)
    ]


def matadd_int(A, B):
    return [[A[r][c] + B[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def matscale_int(s, A):
    return [[s * A[r][c] for c in range(len(A[0]))] for r in range(len(A))]


def zero_mat(r, c):
    return [[0 for _ in range(c)] for _ in range(r)]


def delta_inj_matrix(n, i):
    """Column matrix of delta^i : [n-1] -> [n] as n-by-1? No: (n+1) x n indicator matrix on canonical finite sets."""
    # Object [m] has m+1 points {0, ..., m}. delta^i : [n-1] -> [n] has size (n+1) x n.
    mat = zero_mat(n + 1, n)
    for x in range(n):
        img = x if x < i else x + 1
        mat[img][x] = 1
    return mat


def verify_coface_and_diff_basis():
    """Verify simplicial/augmented coface relations, u_Delta^2 = 0, and d_{i,n+1} d_{i,n} = 0."""
    checks = 0
    for n in range(1, 7):
        # Coface identity delta^j o delta^i == delta^i o delta^{j-1} for 0 <= i < j <= n+1
        for i in range(n + 1):
            for j in range(i + 1, n + 2):
                lhs = matmul_int(delta_inj_matrix(n + 1, j), delta_inj_matrix(n, i))
                rhs = matmul_int(delta_inj_matrix(n + 1, i), delta_inj_matrix(n, j - 1))
                assert lhs == rhs
                checks += 1

        # Partial differential basis d_{i,n} = sum_{j=i}^n (-1)^j delta^j : [n-1] -> [n]
        def d_partial(idx, deg):
            res = zero_mat(deg + 1, deg)
            for j in range(idx, deg + 1):
                term = matscale_int((-1) ** j, delta_inj_matrix(deg, j))
                res = matadd_int(res, term)
            return res

        # Key lemma identity (Lemma lem:ssimp-free-over-omega): d_{i, n+1} o d_{i, n} == 0 for 0 <= i <= n
        for idx in range(n + 1):
            comp = matmul_int(d_partial(idx, n + 1), d_partial(idx, n))
            assert comp == zero_mat(n + 2, n)
            checks += 1

        # Check inverse change of basis: delta^i == (-1)^i * (d_{i,n} - d_{i+1,n})
        for idx in range(n + 1):
            d_next = zero_mat(n + 1, n) if idx == n else d_partial(idx + 1, n)
            diff = matadd_int(d_partial(idx, n), matscale_int(-1, d_next))
            recovered = matscale_int((-1) ** idx, diff)
            assert recovered == delta_inj_matrix(n, idx)
            checks += 1
    return checks


def cubical_relation_and_sign_embedding_check():
    """Verify cubical face relations, u_square^2 = 0, and v o u_a = u_square."""
    checks = 0
    # Vertices of square_n are 2^n tuples in {0,1}^n
    for n in range(1, 5):
        def cube_face(deg, i, eps):
            # delta_i^eps : square_{deg-1} -> square_deg (1 <= i <= deg), matrix 2^deg x 2^{deg-1}
            rows, cols = 1 << deg, 1 << (deg - 1)
            mat = zero_mat(rows, cols)
            bit_pos = deg - i  # big-endian index i in 1..deg
            for mask in range(cols):
                low = mask & ((1 << bit_pos) - 1)
                high = (mask >> bit_pos) << (bit_pos + 1)
                img = high | (eps << bit_pos) | low
                mat[img][mask] = 1
            return mat

        # Cubical relation (eq:cubical-face-relations):
        # delta_j^eta o delta_i^eps == delta_i^eps o delta_{j-1}^eta for 1 <= i < j <= n+1
        for i in range(1, n + 1):
            for j in range(i + 1, n + 2):
                for eps in (0, 1):
                    for eta in (0, 1):
                        lhs = matmul_int(cube_face(n + 1, j, eta), cube_face(n, i, eps))
                        rhs = matmul_int(cube_face(n + 1, i, eps), cube_face(n, j - 1, eta))
                        assert lhs == rhs
                        checks += 1

        # Verify u_square(d_{n+1}) o u_square(d_n) == 0 where u_square(d_n) = sum_{i=1}^n (-1)^{i-1}(delta_i^1 - delta_i^0)
        def u_sq(deg):
            res = zero_mat(1 << deg, 1 << (deg - 1))
            for i in range(1, deg + 1):
                diff = matadd_int(cube_face(deg, i, 1), matscale_int(-1, cube_face(deg, i, 0)))
                res = matadd_int(res, matscale_int((-1) ** (i - 1), diff))
            return res

        sq_comp = matmul_int(u_sq(n + 1), u_sq(n))
        assert sq_comp == zero_mat(1 << (n + 1), 1 << (n - 1))
        checks += 1

        # Check formal coefficient match of v o u_a == u_square on generator d_n:
        # u_a(d_{n-1}) uses (-1)^i delta^i (0 <= i <= n-1); v(delta^i) = delta_{i+1}^1 - delta_{i+1}^0
        # => v(u_a(d_{n-1})) = sum_{i=0}^{n-1} (-1)^i (delta_{i+1}^1 - delta_{i+1}^0) = sum_{j=1}^n (-1)^{j-1}(delta_j^1 - delta_j^0) == u_square(d_n)!
        v_ua = zero_mat(1 << n, 1 << (n - 1))
        for i in range(n):
            diff = matadd_int(cube_face(n, i + 1, 1), matscale_int(-1, cube_face(n, i + 1, 0)))
            v_ua = matadd_int(v_ua, matscale_int((-1) ** i, diff))
        assert v_ua == u_sq(n)
        checks += 1
    return checks


def main():
    c1 = verify_coface_and_diff_basis()
    c2 = cubical_relation_and_sign_embedding_check()
    total = c1 + c2
    payload = {
        "paper": "2605.07573",
        "author": "Atabey Kaygun",
        "coface_basis_checks": c1,
        "cubical_checks": c2,
        "total_checks": total,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("PAPER=2605.07573")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
