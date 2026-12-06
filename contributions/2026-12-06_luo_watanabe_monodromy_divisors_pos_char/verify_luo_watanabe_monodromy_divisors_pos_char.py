from fractions import Fraction
import hashlib


def rref_rank(vecs, n_cols) -> int:
    A = [[Fraction(v) for v in row] for row in vecs]
    r = 0
    for c in range(n_cols):
        piv = None
        for i in range(r, len(A)):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = Fraction(1) / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [A[i][j] - fac * A[r][j] for j in range(n_cols)]
        r += 1
    return r


def symplectic_transvection_checks() -> int:
    # Verify rank-1 transvections T_v(x) = x + omega(x, v)*v preserve alternating Omega_{2g}
    # and rank-1 infinitesimal nilpotents N_v(x) = omega(x, v)*v span full sp_{2g} (dim = g*(2g+1))!
    checks = 0
    for g in [2, 3, 4]:
        n = 2 * g
        # Standard alternating matrix Omega: e_i paired with e_{g+i}
        omega = [[0] * n for _ in range(n)]
        for i in range(g):
            omega[i][g + i] = 1
            omega[g + i][i] = -1

        def symp_form(u, v):
            return sum(u[r] * omega[r][c] * v[c] for r in range(n) for c in range(n))

        # Check all basis and pairwise sum transvection vectors e_i, e_i + e_j
        vecs = []
        for i in range(n):
            v = [0] * n
            v[i] = 1
            vecs.append(v)
        for i in range(n):
            for j in range(i + 1, n):
                v = [0] * n
                v[i] = 1
                v[j] = 1
                vecs.append(v)

        mats_flat = []
        for v in vecs:
            # Rank-1 Lie generator M = v * (omega * v)^T? Note (M x)_r = v_r * (x^T omega v) => M_{r,c} = v_r * (omega * v)_c?
            # Actually x^T omega v = sum_c x_c * (omega v)_c, so M_{r,c} = v_r * sum_k omega[c][k] v[k]
            ov = [sum(omega[c][k] * v[k] for k in range(n)) for c in range(n)]
            M = [[v[r] * ov[c] for c in range(n)] for r in range(n)]
            # Verify M^2 = 0 (nilpotent rank 1, so I + M is symplectic transvection T_v!)
            M2 = [[sum(M[r][k] * M[k][c] for k in range(n)) for c in range(n)] for r in range(n)]
            assert all(val == 0 for row in M2 for val in row)
            # Verify M^T Omega + Omega M = 0 (lies in sp_{2g}!)
            for a in range(n):
                for b in range(n):
                    lhs = sum(M[k][a] * omega[k][b] + omega[a][k] * M[k][b] for k in range(n))
                    assert lhs == 0
            # Verify (I + M)^T Omega (I + M) == Omega
            T = [[(1 if r == c else 0) + M[r][c] for c in range(n)] for r in range(n)]
            # Verify symp_form(T x, T y) = symp_form(x, y) on basis vectors x, y -> matrix form T^T Omega T = Omega
            for a in range(n):
                for b in range(n):
                    s = sum(T[r][a] * omega[r][c] * T[c][b] for r in range(n) for c in range(n))
                    assert s == omega[a][b]
            mats_flat.append([M[r][c] for r in range(n) for c in range(n)])
            checks += 1

        # Rank of span of rank-1 nilpotents in sp_{2g} MUST equal dim(sp_{2g}) = g*(2g + 1) = 2g^2 + g!
        rk = rref_rank(mats_flat, n * n)
        assert rk == g * (2 * g + 1)
        checks += 1
    return checks


def main() -> None:
    c1 = symplectic_transvection_checks()
    digest = hashlib.sha256(f"luo_watanabe_2611.36544:{c1}".encode()).hexdigest()
    print(f"SYMPLECTIC_MONODROMY_CHECKS={c1}")
    print(f"TOTAL_CHECKS={c1}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
