import hashlib
import json
from fractions import Fraction


def qext_mul(a, b, d):
    return (a[0] * b[0] + d * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qext_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def qext_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def qext_bar(a):
    return (a[0], -a[1])


def qext_inv(a, d):
    n = a[0] * a[0] - d * a[1] * a[1]
    assert n != 0
    return (a[0] / n, -a[1] / n)


def mat3_mul(A, B, d):
    Z = (Fraction(0), Fraction(0))
    res = [[Z for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            acc = Z
            for k in range(3):
                acc = qext_add(acc, qext_mul(A[i][k], B[k][j], d))
            res[i][j] = acc
    return res


def mat3_dagger(A):
    return [[qext_bar(A[j][i]) for j in range(3)] for i in range(3)]


def mat3_det(A, d):
    t1 = qext_mul(A[0][0], qext_sub(qext_mul(A[1][1], A[2][2], d), qext_mul(A[1][2], A[2][1], d)), d)
    t2 = qext_mul(A[0][1], qext_sub(qext_mul(A[1][0], A[2][2], d), qext_mul(A[1][2], A[2][0], d)), d)
    t3 = qext_mul(A[0][2], qext_sub(qext_mul(A[1][0], A[2][1], d), qext_mul(A[1][1], A[2][0], d)), d)
    return qext_add(qext_sub(t1, t2), t3)


def verify_su3_hermitian_form_and_torus():
    """Verify exact SU_3 hermitian form h(x,y,z) = x*bar(z) + y*bar(y) + z*bar(x), tori, and root elements."""
    checks = 0
    ZERO = (Fraction(0), Fraction(0))
    ONE = (Fraction(1), Fraction(0))
    H = [
        [ZERO, ZERO, ONE],
        [ZERO, ONE, ZERO],
        [ONE, ZERO, ZERO],
    ]

    for d in (2, 3, 5, 7):
        # 1. K-split torus diag(s, 1, s^{-1}) with s in F^* preserves H and has det = 1
        for u in (Fraction(2), Fraction(3, 2), Fraction(-5, 3)):
            s = (u, Fraction(0))
            s_inv = (Fraction(1) / u, Fraction(0))
            S_mat = [
                [s, ZERO, ZERO],
                [ZERO, ONE, ZERO],
                [ZERO, ZERO, s_inv],
            ]
            assert mat3_det(S_mat, d) == ONE
            assert mat3_mul(mat3_mul(mat3_dagger(S_mat), H, d), S_mat, d) == H
            checks += 2

        # 2. Maximal L-torus diag(lambda, bar(lambda)*lambda^{-1}, bar(lambda)^{-1})
        for lam in [(Fraction(1), Fraction(1)), (Fraction(2), Fraction(1)), (Fraction(3), Fraction(-2))]:
            lam_bar = qext_bar(lam)
            lam_inv = qext_inv(lam, d)
            lam_bar_inv = qext_inv(lam_bar, d)
            mid = qext_mul(lam_bar, lam_inv, d)
            T_mat = [
                [lam, ZERO, ZERO],
                [ZERO, mid, ZERO],
                [ZERO, ZERO, lam_bar_inv],
            ]
            assert mat3_det(T_mat, d) == ONE
            assert mat3_mul(mat3_mul(mat3_dagger(T_mat), H, d), T_mat, d) == H
            checks += 2

        # 3. Unitary unipotent root matrix in SU_3(L):
        # u(alpha, beta) = [[1, -bar(alpha), beta], [0, 1, alpha], [0, 0, 1]] preserves H iff
        # beta + bar(beta) + alpha*bar(alpha) == 0!! (Norm-trace equation defining Picard/Heisenberg root group!)
        for alpha in [(Fraction(1), Fraction(1)), (Fraction(2), Fraction(0)), (Fraction(0), Fraction(1))]:
            n_alpha = qext_mul(alpha, qext_bar(alpha), d)
            assert n_alpha[1] == 0
            # Choose beta = -n_alpha/2 + y*sqrt(d), so beta + bar(beta) = -n_alpha!
            for y in (Fraction(0), Fraction(1), Fraction(-2)):
                beta = (-n_alpha[0] / 2, y)
                m_abar = (-qext_bar(alpha)[0], -qext_bar(alpha)[1])
                U_mat = [
                    [ONE, m_abar, beta],
                    [ZERO, ONE, alpha],
                    [ZERO, ZERO, ONE],
                ]
                assert mat3_det(U_mat, d) == ONE
                assert mat3_mul(mat3_mul(mat3_dagger(U_mat), H, d), U_mat, d) == H
                # Verify subgroup congruence reduction: if alpha = c*sqrt(d) and beta = y*sqrt(d)? Here (1 + 2y + ...)
                # Also verify composition with K-split torus diag(s, 1, s^{-1}) stays in SU_3!
                S2 = [[(Fraction(2), Fraction(0)), ZERO, ZERO], [ZERO, ONE, ZERO], [ZERO, ZERO, (Fraction(1, 2), Fraction(0))]]
                P = mat3_mul(S2, U_mat, d)
                assert mat3_det(P, d) == ONE
                assert mat3_mul(mat3_mul(mat3_dagger(P), H, d), P, d) == H
                checks += 4
    return checks


def main():
    total = verify_su3_hermitian_form_and_torus()
    payload = {
        "paper": "2604.03887",
        "author": "Claudio Bravo",
        "total_checks": total,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("PAPER=2604.03887")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
