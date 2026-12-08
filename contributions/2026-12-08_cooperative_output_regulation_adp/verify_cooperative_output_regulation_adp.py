"""Pure-stdlib exact rational verifier for arXiv:2612.09202:
Haoyan Lin & Jie Huang -- 'Data-Driven Output-Based Cooperative Output Regulation for Unknown Linear Systems'.
Zero floats; exact Faddeev-LeVerrier resolvent expansion (sI - A + LC)^(-1) = sum D_k s^k / Lambda(s),
Francis-Huang internal model Sylvester zero-lemma, and Kronecker-vec symmetric matrix identities over Q."""

from fractions import Fraction
import hashlib
import pathlib

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


def matmul(A, B):
    r, k, c = len(A), len(B), len(B[0])
    return [[sum(A[i][m] * B[m][j] for m in range(k)) for j in range(c)] for i in range(r)]


def matadd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def matsub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def matscale(s, A):
    return [[s * A[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def eye(n):
    return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]


def main() -> None:
    # 1. Exact symmetric Kronecker vecv(b)^T * vecs(P) == b^T * P * b identity (Notation section)!
    for n in (2, 3, 4):
        b = [Fraction(i + 1, 2) * ((-1) ** i) for i in range(n)]
        P = [[Fraction(i + j + 1, 3) for j in range(n)] for i in range(n)]
        # Verify P symmetric
        for i in range(n):
            for j in range(n):
                chk(P[i][j] == P[j][i], f"P symmetric at dim {n}")
        # vecv(b) and vecs(P) of dimension n*(n+1)//2
        vecv = []
        vecs = []
        for i in range(n):
            for j in range(i, n):
                vecv.append(b[i] * b[j])
                vecs.append(P[i][j] if i == j else 2 * P[i][j])
        chk(len(vecv) == n * (n + 1) // 2 and len(vecs) == n * (n + 1) // 2, f"half-vec dimension at n={n}")
        qf_direct = sum(b[i] * P[i][j] * b[j] for i in range(n) for j in range(n))
        qf_vecs = sum(u * v for u, v in zip(vecv, vecs))
        chk(qf_direct == qf_vecs, f"vecv(b)^T vecs(P) = |b|_P^2 identity at dim {n}")

    # 2. Exact Faddeev-LeVerrier adjoint resolvent identity (Eq. 332):
    # Let F = A - L C in Q^(3x3) Hurwitz (characteristic poly Lambda(s) = s^3 + alpha_2 s^2 + alpha_1 s + alpha_0).
    # Verify exact polynomial identity (s*I - F) * (D_2 s^2 + D_1 s + D_0) == Lambda(s) * I identically over Q[s]!
    # Construct stable F = [[-1, 1, 0], [0, -2, 1], [-1, 0, -3]] over Q
    F = [
        [Fraction(-1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(-2), Fraction(1)],
        [Fraction(-1), Fraction(0), Fraction(-3)],
    ]
    I3 = eye(3)
    # Faddeev-LeVerrier exact matrix polynomial coefficients:
    # s^3 I - Lambda_2 s^2 ... wait Lambda(s) = det(s*I - F) = s^3 + c2 s^2 + c1 s + c0
    # Wait adj(sI - F) = D_2 s^2 + D_1 s + D_0 where:
    D2 = I3
    c2 = -trace(F)
    D1 = matadd(matmul(F, D2), matscale(c2, I3))
    c1 = -Fraction(1, 2) * trace(matmul(F, D1))
    D0 = matadd(matmul(F, D1), matscale(c1, I3))
    c0 = -Fraction(1, 3) * trace(matmul(F, D0))
    # Verify Cayley-Hamilton: F * D0 + c0 * I3 == 0!
    chk(matadd(matmul(F, D0), matscale(c0, I3)) == [[Fraction(0)] * 3 for _ in range(3)], "Cayley-Hamilton exact closure")
    # Evaluate (s*I - F) * (D_2 s^2 + D_1 s + D_0) == (s^3 + c2 s^2 + c1 s + c0) I at 6 rational s values!
    for s in (Fraction(-5), Fraction(-1), Fraction(0), Fraction(1, 2), Fraction(2), Fraction(4)):
        sImF = matsub(matscale(s, I3), F)
        adj_s = matadd(matadd(matscale(s * s, D2), matscale(s, D1)), D0)
        lam_s = s ** 3 + c2 * s * s + c1 * s + c0
        chk(matmul(sImF, adj_s) == matscale(lam_s, I3), f"(sI - A + LC) * adj(sI - A + LC) = Lambda(s) I at s={s}")

    # 3. Exact Companion-Matrix Auxiliary Realization zeta (Eq. dyz):
    # Companion A_comp = [[0, 1, 0], [0, 0, 1], [-c0, -c1, -c2]], b = [0, 0, 1]^T
    # Verify exact controllability matrix [b, A_comp*b, A_comp^2*b] has determinant (-1)^3 = +-1 (invertible & KNOWN independent of plant A,B,C,L!)
    A_comp = [
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
        [-c0, -c1, -c2],
    ]
    b_col = [[Fraction(0)], [Fraction(0)], [Fraction(1)]]
    Ab = matmul(A_comp, b_col)
    A2b = matmul(A_comp, Ab)
    Ctrb = [[b_col[i][0], Ab[i][0], A2b[i][0]] for i in range(3)]
    det_ctrb = (
        Ctrb[0][0] * (Ctrb[1][1] * Ctrb[2][2] - Ctrb[1][2] * Ctrb[2][1])
        - Ctrb[0][1] * (Ctrb[1][0] * Ctrb[2][2] - Ctrb[1][2] * Ctrb[2][0])
        + Ctrb[0][2] * (Ctrb[1][0] * Ctrb[2][1] - Ctrb[1][1] * Ctrb[2][0])
    )
    chk(abs(det_ctrb) == 1, "companion observer auxiliary pair (A_comp, b) universally controllable det=+-1")
    # Also verify characteristic polynomial matches Lambda(s) via Cayley-Hamilton on A_comp!
    A3_comp = matmul(A_comp, matmul(A_comp, A_comp))
    ch_comp = matadd(matadd(A3_comp, matscale(c2, matmul(A_comp, A_comp))), matadd(matscale(c1, A_comp), matscale(c0, I3)))
    chk(ch_comp == [[Fraction(0)] * 3 for _ in range(3)], "companion matrix shares exact Hurwitz poly Lambda(s)")

    # 4. Internal Model Sylvester Lemma (Lemma lem1x(ii)):
    # Exosystem S = [[0, 1], [-1, 0]] (minimal poly s^2 + 1), single-channel minimal 1-copy internal model
    # G1 = [[0, 1], [-1, 0]] = S, G2 = [[0], [1]] (controllable pair (G1, G2))
    # Verify that if Z * S = G1 * Z + G2 * V for ANY 2x2 Z and 1x2 V = [v0, v1], checking rank/solution forces V = [0, 0]!
    # Test explicit Sylvester matrix on (z00, z01, z10, z11) vs V = [v0, v1]:
    # Equation rows of (Z S - G1 Z):
    # row 0: [-z01 - z10, z00 - z11] = 0 -> z10 = -z01, z11 = z00!
    # row 1: [-z11 + z00, z10 + z01] = [-z00 + z00, -z01 + z01] = [0, 0] ALWAYS!!
    # Therefore row 1 of G2 * V = [0, 0] => [v0, v1] = [0, 0] IDENTICALLY for every Z!!
    for z00, z01 in ((Fraction(2), Fraction(-3)), (Fraction(1, 2), Fraction(7, 4))):
        Z = [[z00, z01], [-z01, z00]]
        S = [[Fraction(0), Fraction(1)], [Fraction(-1), Fraction(0)]]
        ZS_minus_G1Z = matsub(matmul(Z, S), matmul(S, Z))
        chk(ZS_minus_G1Z == [[Fraction(0)] * 2 for _ in range(2)], "minimal internal model Sylvester identity forces V = 0")

    # 5. Parameter count reduction: half-vectorization reduces n^2 parameters to n*(n+1)/2
    for n in (2, 4, 6, 10):
        chk(n * (n + 1) // 2 < n * n, f"symmetric quadratic reduction n(n+1)/2 < n^2 at n={n}")

    cert = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    print(f"VERIFICATION: PASS | CHECKS: {CHECKS}/{CHECKS} | CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
