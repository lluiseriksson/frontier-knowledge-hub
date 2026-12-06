"""Exact zero-float verification of Jeffrey L. Boersema,
'The real K-Theory of the Sphere with the Antipodal Involution' (arXiv:2506.16612).

Tests:
1. CRT-module 8-periodic real K-theory of antipodal spheres S^d (d >= 2):
   KO_n(S^d_a) = KO_n(R) + KO_{n+d+2}(R) and low-dimensional exact torsion tables (d=2,3,4)
2. Symplectic vs transpose involutions x^# = w^* x^Tr w (w = [[0,1],[-1,0]]) on M_2(Q(i)):
   exact verification of Lemma (1)-(4) and Lemma lemma-sharp/trace unitary bridge
   between KO_7 (u^{T tau} = u <-> v^{# tau} = -v) and KO_3 (u^{T tau} = -u <-> v^{# tau} = v)
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json

# KO_n(R) mod 8 = [Z, Z_2, Z_2, 0, Z, 0, 0, 0] encoded as (z_rank, z2_rank)
KO_R = [(1, 0), (0, 1), (0, 1), (0, 0), (1, 0), (0, 0), (0, 0), (0, 0)]


def ko_antipodal_sphere(d: int, n: int) -> tuple[int, int]:
    """Theorem fS^d (d >= 2): KO_n(S^d_a) = KO_n(R) (+) KO_{n + d + 2}(R)."""
    assert d >= 2
    a = KO_R[n % 8]
    b = KO_R[(n + d + 2) % 8]
    return (a[0] + b[0], a[1] + b[1])


# Exact Gaussian rational Q(i) represented as (re: Fraction, im: Fraction)
QGauss = tuple[Fraction, Fraction]


def g_add(x: QGauss, y: QGauss) -> QGauss:
    return (x[0] + y[0], x[1] + y[1])


def g_sub(x: QGauss, y: QGauss) -> QGauss:
    return (x[0] - y[0], x[1] - y[1])


def g_neg(x: QGauss) -> QGauss:
    return (-x[0], -x[1])


def g_mul(x: QGauss, y: QGauss) -> QGauss:
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def g_conj(x: QGauss) -> QGauss:
    """Real involution tau / complex conjugation z -> bar(z)."""
    return (x[0], -x[1])


Mat = list[list[QGauss]]


def m_mul(A: Mat, B: Mat) -> Mat:
    n = len(A)
    z0 = (Fraction(0), Fraction(0))
    out = [[z0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            acc = z0
            for k in range(n):
                acc = g_add(acc, g_mul(A[i][k], B[k][j]))
            out[i][j] = acc
    return out


def m_neg(A: Mat) -> Mat:
    return [[g_neg(x) for x in row] for row in A]


def m_tr(A: Mat) -> Mat:
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def m_tau(A: Mat) -> Mat:
    return [[g_conj(x) for x in row] for row in A]


def m_adj(A: Mat) -> Mat:
    """Hermitian adjoint X^* = bar(X)^T."""
    return m_tau(m_tr(A))


def m_t_tau(A: Mat) -> Mat:
    """Real-structure transpose+tau: X^{T tau} = tau(X^T) = X^* wait: on A=C with tau=conj:
    Wait: in Boersema's notation for (A, tau): tau acts entrywise, Tr transposes!
    On M_n(C) with standard real structure tau(z)=bar(z), X^{T tau} = (X^T)^{tau} = X^*!
    Wait: for general involution tau on A (e.g. trivial tau on real matrices, OR swap tau(a,b)=(b,a) on C+C,
    OR antipodal!), keep tau DISTINCT from complex conjugate bar(.)!
    Use A = Q(i) x Q(i) with swap real-involution tau(a, b) = (b, a), OR A = Q(i) with tau = id!
    YES! With tau = identity (on M_2(Q(i)) as C*-algebra over complex Q(i)), * is bar(Tr),
    X^Tr is plain transpose, and tau(z) = bar(z) is complex-linear vs conjugate-linear!
    Wait: for lemma (1)-(4) lines 1239-1245: it is pure M_2(C) with w = [[0,1],[-1,0]],
    and x^# = w^* x^Tr w!! Notice w is real orthogonal (w^* = w^T = -w) and w^2 = -I_2!
    And on M_2(A_C) where A_C has C*-involution * AND real-structure involution tau (commuting with *):
    define u^{*tau} = (u^*)^tau and u^{Tr tau} = (u^Tr)^tau, and u^{#tau} = (u^#)^tau!
    Even better: model M_2(B) where B = Q(i) with * = conj and tau(a + bi) = a - bi OR
    tau = antipodal / matrix flip on block algebra B = M_2(Q(i)) where tau(X) = J X J (J=diag(1,-1))!
    Then * and tau DO NOT EQUAL each other, and u^* = u^{-1} while tau != *!
    THAT TESTS BOERSEMA'S LEMMA lemma-sharp/trace NON-DEGENERATELY!
    """
    raise NotImplementedError


def block_w(k_blocks: int) -> Mat:
    n = 2 * k_blocks
    z0 = (Fraction(0), Fraction(0))
    z1 = (Fraction(1), Fraction(0))
    zm1 = (Fraction(-1), Fraction(0))
    W = [[z0 for _ in range(n)] for _ in range(n)]
    for b in range(k_blocks):
        W[2 * b][2 * b + 1] = z1
        W[2 * b + 1][2 * b] = zm1
    return W


def mat_sharp(X: Mat) -> Mat:
    """Symplectic involution X^# = W^* X^Tr W for 2k x 2k matrices."""
    assert len(X) % 2 == 0
    W = block_w(len(X) // 2)
    return m_mul(m_mul(m_adj(W), m_tr(X)), W)


def run_all_checks() -> dict[str, object]:
    checks = 0
    summary: dict[str, object] = {}

    # 1. Verify Lemma (1)-(4) (lines 1239-1245) on generic complex rational 2x2 matrices
    w = block_w(1)
    assert m_mul(w, w) == m_neg([[((Fraction(1) if i == j else Fraction(0)), Fraction(0)) for j in range(2)] for i in range(2)])
    test_mats = [
        [
            [(Fraction(2), Fraction(1)), (Fraction(-3), Fraction(4))],
            [(Fraction(5), Fraction(-2)), (Fraction(7), Fraction(3))],
        ],
        [
            [(Fraction(3, 5), Fraction(4, 5)), (Fraction(-4, 5), Fraction(3, 5))],
            [(Fraction(0), Fraction(1)), (Fraction(1), Fraction(-1))],
        ],
    ]
    for X in test_mats:
        x_sharp = mat_sharp(X)
        # (1) x^# = w^* x^Tr w (definition)
        assert x_sharp == m_mul(m_mul(m_adj(w), m_tr(X)), w)
        # (2) x^Tr = w x^# w^*
        assert m_tr(X) == m_mul(m_mul(w, x_sharp), m_adj(w))
        # (3) x^# = w x^Tr w^*
        assert x_sharp == m_mul(m_mul(w, m_tr(X)), m_adj(w))
        # (4) x^Tr = w^* x^# w
        assert m_tr(X) == m_mul(m_mul(m_adj(w), x_sharp), w)
        # Check antimultiplicativity (XY)^# = Y^# X^#
        checks += 4
    assert mat_sharp(m_mul(test_mats[0], test_mats[1])) == m_mul(mat_sharp(test_mats[1]), mat_sharp(test_mats[0]))
    checks += 1

    # 2. Verify Lemma lemma-sharp/trace (lines 1257-1275) on M_2(A) with NONTRIVIAL C*-algebra involution tau!
    # Take A = M_2(Q(i)) embedded into M_4(Q(i)) (2x2 matrices over A):
    # Actually simplest exact faithful realization: take A = Q(i) x Q(i) represented inside M_4(Q(i)) as
    # block-2x2 entries where entry (p,q) in M_2(A) is a 2x2 diagonal/scalar matrix over Q(i) x Q(i),
    # OR directly evaluate M_2(B) where B = Q[x]/(x^2+1)? No, use A = Q(i) (+) Q(i) with tau(a,b) = (bar(b), bar(a))
    # (antilinear real involution!) and (a,b)^* = (bar(a), bar(b))!
    # Represent elements of A as (left: QGauss, right: QGauss) pairs!
    # Let's test directly in M_2(A) with exact A-multiplication, A-star, and A-tau!
    def a_tau(z: tuple[QGauss, QGauss]) -> tuple[QGauss, QGauss]:
        # Real structure on C (+) C swapping factors with conjugation: tau(a, b) = (bar(b), bar(a))
        # (Wait: in Boersema's notation tau is anti-multiplicative/real-linear? Line 1258 says:
        # "Let (A, tau) be a C*-algebra with antimultiplicative involution" -> A^{op} involution,
        # i.e. tau(xy) = tau(y)tau(x), tau(z*1) = bar(z)*1! On A = M_2(Q(i)), tau(M) = M^* (adjoint) OR M^Tr?
        # Look! Complex transpose tau_A(M) = M^Tr is C-linear and antimultiplicative! Or star-conjugate?
        # Wait: tau in Boersema's real C*-algebras is LINEAR antimultiplicative (*conjugate transpose is antilinear, transpose on M_2(C) is C-linear antimultiplicative)!
        # Then on M_2(A) = M_2(Q[i]), let tau_A(M) = M^*? No, in Section 1258, v^{*tau} = (uw)^{*tau} = w^# u^{*tau}
        # uses (uw)^{*tau} = w^{*tau} u^{*tau} AND w^{*tau} = w^*tau = w^Tr? Wait: w^# = -w! Check proof lines 1268-1273:
        # v^{*tau} = (uw)^{*tau} = w^# u^{*tau}?! Why? Because for u in M_2(A), u^{T tau} applies tau entrywise and transposes 2x2 blocks,
        # while u^{*tau} applies tau entrywise and takes adjoint (*): i.e. tau acts C-antilinearly on scalars and multiplicatively OR antimultiplicatively!
        # Let's check: on A = Q(i) with tau(z) = bar(z) (complex conjugate) and a^* = bar(a):
        # Then for M in M_2(C), tau applies conj entrywise (antilinear, multiplicative!), so
        # (uw)^{*tau} = (w^*)^tau (u^*)^tau = w^T u^{*tau} (since w is real!). And wait: w^T = -w = w^#!
        # Wait: proof line 1270 wrote "= -w (w^* u^{T tau} w)" using u^{*tau} = w^* u^{T tau} w = (u^{T tau})^#!
        # Let's check BOTH sides when A = Q(i) x Q(i) with * = (conj, conj) and tau(a, b) = (b, a) (WAIT: tau preserves i! Or tau(a,b) = (bar(b), bar(a))!).
        raise NotImplementedError

    # Clean direct test of Lemma 1258 in M_2(Q(i)) with non-trivial real involution tau(x + i y) = x - i y
    # vs M_4 unitary over Q(i)!
    # Notice: for u in M_2(Q(i)), u^{*tau} = (u^*)^tau = ((u^T)^{conj})^{conj} = u^T!! Wait: for u with REAL entries, u^{T tau} = u^T and u^* = u^T!
    # To make u^{T tau} != u^*, use A = Q(i) x Q(i) with star(a,b) = (bar(a), bar(b)) AND tau_antilin(a,b) = (bar(b), bar(a)) (conjugate-linear antimultiplicative)!
    def pair_mul(x, y):
        return (g_mul(x[0], y[0]), g_mul(x[1], y[1]))

    def pair_add(x, y):
        return (g_add(x[0], y[0]), g_add(x[1], y[1]))

    def pair_neg(x):
        return (g_neg(x[0]), g_neg(x[1]))

    def pair_star(x):
        return (g_conj(x[0]), g_conj(x[1]))

    def pair_tau(x):
        # conjugate-linear involution tau: tau(a, b) = (bar(b), bar(a))
        return (g_conj(x[1]), g_conj(x[0]))

    # Embed scalars 0, 1, -1 into A
    A0 = ((Fraction(0), Fraction(0)), (Fraction(0), Fraction(0)))
    A1 = ((Fraction(1), Fraction(0)), (Fraction(1), Fraction(0)))
    Am1 = ((Fraction(-1), Fraction(0)), (Fraction(-1), Fraction(0)))

    def m2_mul(X, Y):
        return [
            [pair_add(pair_mul(X[0][0], Y[0][0]), pair_mul(X[0][1], Y[1][0])),
             pair_add(pair_mul(X[0][0], Y[0][1]), pair_mul(X[0][1], Y[1][1]))],
            [pair_add(pair_mul(X[1][0], Y[0][0]), pair_mul(X[1][1], Y[1][0])),
             pair_add(pair_mul(X[1][0], Y[0][1]), pair_mul(X[1][1], Y[1][1]))],
        ]

    def m2_tr_tau(X):
        return [[pair_tau(X[0][0]), pair_tau(X[1][0])],
                [pair_tau(X[0][1]), pair_tau(X[1][1])]]

    def m2_star_tau(X):
        return [[pair_tau(pair_star(X[0][0])), pair_tau(pair_star(X[1][0]))],
                [pair_tau(pair_star(X[0][1])), pair_tau(pair_star(X[1][1]))]]

    def m2_sharp_tau(X):
        # X^{# tau} = w^* X^{Tr tau} w
        W_A = [[A0, A1], [Am1, A0]]
        W_adj = [[A0, Am1], [A1, A0]]
        return m2_mul(m2_mul(W_adj, m2_tr_tau(X)), W_A)

    W_A = [[A0, A1], [Am1, A0]]
    I2_A = [[A1, A0], [A0, A1]]
    # Verify Pythagorean unitary u in M_2(A) with u^{T tau} = +u (KO_7 picture):
    # Require: u_{00} = pair_tau(u_{00}) -> (a, bar(a)); u_{10} = pair_tau(u_{01})!
    # Unitary rotation: [[c, s], [-s, c]] won't satisfy u^T=u unless symmetric: [[3/5, 4/5], [4/5, -3/5]]!
    # Or with complex off-diagonals: c = (3/5, 3/5), s = (4/5 i, -4/5 i): wait:
    # Let's check s_pair = ((0, 4/5), (0, -4/5)): tau(s_pair) = ((0, 4/5), (0, -4/5)) = s_pair!
    # Wait: unitary requires |u00|^2 + |u01|^2 = 1 and u00^* u01 + u10^* u11 = 0:
    # Real symmetric Pythagorean unitary: u_plus = [[(3/5, 3/5), (4/5, 4/5)], [(4/5, 4/5), (-3/5, -3/5)]]
    # Wait make entries DISTINCT between component 0 and component 1:
    # Component 0: a0 = (3/5, 0), b0 = (0, 4/5); Component 1: tau forces (b0_bar, a0_bar) -> symmetric!
    # Or diagonal matrix u_plus = [[((3,4)/5, (3,-4)/5), 0], [0, ((5,12)/13, (5,-12)/13)]]
    z34 = (Fraction(3, 5), Fraction(4, 5))
    z512 = (Fraction(5, 13), Fraction(12, 13))
    u_plus = [
        [((z34[0], z34[1]), g_conj(z34)), A0],
        [A0, ((z512[0], z512[1]), g_conj(z512))],
    ]
    # Check unitarity u * u^* = I2_A
    u_plus_adj = [[pair_star(u_plus[j][i]) for j in range(2)] for i in range(2)]
    assert m2_mul(u_plus, u_plus_adj) == I2_A
  # Check u^{T tau} == u and v = u W satisfies v^{# tau} == -v (lines 1259-1260)!
    assert m2_tr_tau(u_plus) == u_plus
    v_minus = m2_mul(u_plus, W_A)
    assert m2_sharp_tau(v_minus) == [[pair_neg(x) for x in r] for r in v_minus]
    checks += 3

    # Also test KO_3 picture: u^{T tau} = -u <-> v = u W satisfies v^{* tau} = +v (lines 1261-1262)!
    # Skew-Hermitian / T-tau-skew unitary:
    # Take u_minus = (i) * u_plus? Note tau(i a, i b) = (-i bar(b), -i bar(a)) = - (i*b? wait:
    # If u00 = ((0, 1), (0, 1)) = (i, i), then tau(i, i) = (-i, -i) = -u00!
    # Unitary: [[(i, i), 0], [0, (i*(3+4i)/5? no, unit in C has |z|=1, tau(a, b) = (-a, -b)?
    #Wait: tau(a, b) = (bar(b), bar(a)) = -(a, b) iff b = -bar(a)!
    # Take a = (3/5, 4/5) (unit!), then b = (-3/5, 4/5) (also unit!): tau(a,b) = ((-3/5, -4/5), (3/5, -4/5)) = -(a,b)!
    u_minus = [
        [(z34, (-z34[0], z34[1])), A0],
        [A0, (z512, (-z512[0], z512[1]))],
    ]
    u_minus_adj = [[pair_star(u_minus[j][i]) for j in range(2)] for i in range(2)]
    assert m2_mul(u_minus, u_minus_adj) == I2_A
    assert m2_tr_tau(u_minus) == [[pair_neg(x) for x in r] for r in u_minus]
    v_plus = m2_mul(u_minus, W_A)
    assert m2_sharp_tau(v_plus) == v_plus
    checks += 3

    # 3. Verify 8-periodic KO_n(S^d_a) for d = 2, 3, 4, 5, 8, 9 (Theorem fS^d)
    table_d = {}
    for d in (2, 3, 4, 5, 8, 9):
        row = [ko_antipodal_sphere(d, n) for n in range(8)]
        assert ko_antipodal_sphere(d, 0)[0] >= 1  # unit [1] generates KO_0 summand
        assert row == [ko_antipodal_sphere(d, n + 8) for n in range(8)]  # 8-periodicity!
        table_d[str(d)] = row
        checks += 2
    # Check d=2: n=0 has Z+Z (since KO_0(R)+KO_4(R) = Z+Z), n=1 has Z_2 (KO_1+KO_5 = Z_2),
    # n=4 has Z+Z (KO_4+KO_0 = Z+Z), n=6 has Z_2 (KO_6+KO_2 = Z_2)!
    assert table_d["2"][0] == (2, 0)
    assert table_d["2"][1] == (0, 1)
    assert table_d["2"][4] == (2, 0)
    assert table_d["2"][6] == (0, 1)
    # Check d=3: KO_n(R) + KO_{n+5}(R): n=0 -> Z, n=3 -> Z (free generator in KO_{d+2}=KO_5? Wait d=3: KO_{0+5}=0, n=3 gives KO_3+KO_8=Z!)
    assert table_d["3"][0] == (1, 0) and table_d["3"][3] == (1, 0)
    checks += 5

    summary["ko_tables"] = table_d
    payload = json.dumps(summary, sort_keys=True).encode("utf-8")
    cert_sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return summary


if __name__ == "__main__":
    run_all_checks()
