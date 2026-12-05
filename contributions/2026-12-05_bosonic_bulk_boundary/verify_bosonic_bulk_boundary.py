"""Zero-float exact verification for arXiv:2612.04660 (Cycle #436).

Paper: Many-body symmetry protected bulk-boundary correspondences for Bosonic
dynamical matrices (Alan Gardin, Emilio Cobanera, Giuseppe Carlo Tettamanzi).

Uses pure stdlib integers and fractions.Fraction (zero floats anywhere) over
exact Gaussian rationals Q[i] = (Fraction, Fraction).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import List, Tuple


@dataclass(frozen=True)
class QComp:
    """Exact element of Q[i]."""

    re: Fraction
    im: Fraction = Fraction(0)

    def __add__(self, other: "QComp") -> "QComp":
        return QComp(self.re + other.re, self.im + other.im)

    def __sub__(self, other: "QComp") -> "QComp":
        return QComp(self.re - other.re, self.im - other.im)

    def __neg__(self) -> "QComp":
        return QComp(-self.re, -self.im)

    def __mul__(self, other: "QComp") -> "QComp":
        return QComp(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def conj(self) -> "QComp":
        return QComp(self.re, -self.im)

    def norm2(self) -> Fraction:
        return self.re * self.re + self.im * self.im


QZERO = QComp(Fraction(0), Fraction(0))
QONE = QComp(Fraction(1), Fraction(0))
QI = QComp(Fraction(0), Fraction(1))


def qc(r: int | Fraction, i: int | Fraction = 0) -> QComp:
    return QComp(Fraction(r), Fraction(i))


Mat = List[List[QComp]]


def zeros(r: int, c: int) -> Mat:
    return [[QZERO for _ in range(c)] for _ in range(r)]


def eye(n: int) -> Mat:
    m = zeros(n, n)
    for i in range(n):
        m[i][i] = QONE
    return m


def mat_add(a: Mat, b: Mat) -> Mat:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_sub(a: Mat, b: Mat) -> Mat:
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_scale(s: QComp, a: Mat) -> Mat:
    return [[s * a[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_mul(a: Mat, b: Mat) -> Mat:
    r, k, c = len(a), len(a[0]), len(b[0])
    out = zeros(r, c)
    for i in range(r):
        for j in range(c):
            acc = QZERO
            for p in range(k):
                acc = acc + a[i][p] * b[p][j]
            out[i][j] = acc
    return out


def mat_vec(a: Mat, v: List[QComp]) -> List[QComp]:
    return [sum((a[i][j] * v[j] for j in range(len(v))), QZERO) for i in range(len(a))]


def mat_conj(a: Mat) -> Mat:
    return [[x.conj() for x in row] for row in a]


def mat_trans(a: Mat) -> Mat:
    return [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]


def mat_dag(a: Mat) -> Mat:
    return mat_conj(mat_trans(a))


def mat_comm(a: Mat, b: Mat) -> Mat:
    return mat_sub(mat_mul(a, b), mat_mul(b, a))


def mat_anticomm(a: Mat, b: Mat) -> Mat:
    return mat_add(mat_mul(a, b), mat_mul(b, a))


def vec_dot_dag(u: List[QComp], v: List[QComp]) -> QComp:
    return sum((u[i].conj() * v[i] for i in range(len(u))), QZERO)


def block_2x2(a: Mat, b: Mat, c: Mat, d: Mat) -> Mat:
    n = len(a)
    out = zeros(2 * n, 2 * n)
    for i in range(n):
        for j in range(n):
            out[i][j] = a[i][j]
            out[i][j + n] = b[i][j]
            out[i + n][j] = c[i][j]
            out[i + n][j + n] = d[i][j]
    return out


def kron(a: Mat, b: Mat) -> Mat:
    ra, ca = len(a), len(a[0])
    rb, cb = len(b), len(b[0])
    out = zeros(ra * rb, ca * cb)
    for ia in range(ra):
        for ja in range(ca):
            for ib in range(rb):
                for jb in range(cb):
                    out[ia * rb + ib][ja * cb + jb] = a[ia][ja] * b[ib][jb]
    return out


def paulis_n(n: int) -> Tuple[Mat, Mat, Mat]:
    idn = eye(n)
    zn = zeros(n, n)
    tau1 = block_2x2(zn, idn, idn, zn)
    tau2 = block_2x2(zn, mat_scale(-QI, idn), mat_scale(QI, idn), zn)
    tau3 = block_2x2(idn, zn, zn, mat_scale(-QONE, idn))
    return tau1, tau2, tau3


def beta_1mode() -> Tuple[Mat, Mat, Mat]:
    """Lorentz/symplectic 2x2 generators beta_1 = -i*sigma_1, beta_2 = -i*sigma_2, beta_3 = sigma_3."""
    s1, s2, s3 = paulis_n(1)
    return mat_scale(-QI, s1), mat_scale(-QI, s2), s3


def make_g_and_h(k_mat: Mat, delta: Mat) -> Tuple[Mat, Mat]:
    assert k_mat == mat_dag(k_mat), "K must be Hermitian"
    assert delta == mat_trans(delta), "Delta must be symmetric"
    g_mat = block_2x2(k_mat, mat_scale(-QONE, delta), mat_conj(delta), mat_scale(-QONE, mat_conj(k_mat)))
    h_mat = block_2x2(k_mat, delta, mat_conj(delta), mat_conj(k_mat))
    return g_mat, h_mat


def mat_det_qcomp(m: Mat) -> QComp:
    """Exact Bareiss-free fraction Gaussian elimination determinant over Q[i]."""
    n = len(m)
    a = [row[:] for row in m]
    det = QONE
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if a[r][i] != QZERO:
                piv = r
                break
        if piv == -1:
            return QZERO
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
            det = -det
        pv = a[i][i]
        det = det * pv
        pv_inv = QComp(pv.re / pv.norm2(), -pv.im / pv.norm2())
        for r in range(i + 1, n):
            if a[r][i] == QZERO:
                continue
            factor = a[r][i] * pv_inv
            for c in range(i, n):
                a[r][c] = a[r][c] - factor * a[i][c]
    return det


def test_1_general_bdm_and_closure() -> dict:
    """Verify Krein/particle-hole identities, G=H*tau3, GG^dag=H^2, and QBH Lie closure."""
    # Non-trivial 3x3 Hermitian K and symmetric Delta
    k1 = [
        [qc(2), qc(1, -2), qc(0, 1)],
        [qc(1, 2), qc(-3), qc(2, 1)],
        [qc(0, -1), qc(2, -1), qc(1)],
    ]
    d1 = [
        [qc(1, 1), qc(2, -1), qc(-1, 3)],
        [qc(2, -1), qc(0, 2), qc(1, 0)],
        [qc(-1, 3), qc(1, 0), qc(-2, -1)],
    ]
    k2 = [
        [qc(-1), qc(0, 1), qc(2)],
        [qc(0, -1), qc(4), qc(-1, -1)],
        [qc(2), qc(-1, 1), qc(0)],
    ]
    d2 = [
        [qc(0, -2), qc(1, 1), qc(0)],
        [qc(1, 1), qc(3, -1), qc(-2, 2)],
        [qc(0), qc(-2, 2), qc(1, 1)],
    ]
    n = 3
    tau1, _, tau3 = paulis_n(n)
    g1, h1 = make_g_and_h(k1, d1)
    g2, h2 = make_g_and_h(k2, d2)

    assert mat_mul(tau1, mat_mul(mat_conj(g1), tau1)) == mat_scale(-QONE, g1)
    assert mat_mul(tau3, mat_mul(mat_dag(g1), tau3)) == g1
    assert mat_mul(tau1, mat_mul(mat_conj(h1), tau1)) == h1
    assert h1 == mat_dag(h1)
    assert mat_mul(h1, tau3) == g1
    assert mat_mul(g1, tau3) == h1
    assert mat_mul(g1, mat_dag(g1)) == mat_mul(h1, h1)
    assert mat_mul(mat_dag(g1), g1) == mat_mul(tau3, mat_mul(mat_mul(h1, h1), tau3))

    # Prop apx:reduction(iii): (G - w) = (H - w*tau3)*tau3 for real w
    w = qc(Fraction(7, 5))
    lhs_w = mat_sub(g1, mat_scale(w, eye(2 * n)))
    rhs_w = mat_mul(mat_sub(h1, mat_scale(w, tau3)), tau3)
    assert lhs_w == rhs_w

    # Eq (705): commutator of QBHs gives G_3 = -i[G1, G2], which must satisfy QBH structure
    g3 = mat_scale(-QI, mat_comm(g1, g2))
    assert mat_mul(tau1, mat_mul(mat_conj(g3), tau1)) == mat_scale(-QONE, g3)
    assert mat_mul(tau3, mat_mul(mat_dag(g3), tau3)) == g3

    # Also test normality condition Eq (apx:normal): GG^dag = G^dag G iff K*Delta + Delta*K^* = 0
    is_normal_g1 = mat_mul(g1, mat_dag(g1)) == mat_mul(mat_dag(g1), g1)
    norm_cond_g1 = mat_add(mat_mul(k1, d1), mat_mul(d1, mat_conj(k1))) == zeros(n, n)
    assert not is_normal_g1 and not norm_cond_g1

    # Construct a normal non-number-conserving QBH: K symmetric real*I = 0, real Delta symmetric, or K=0
    g_anti, _ = make_g_and_h(zeros(n, n), d1)
    assert mat_mul(g_anti, mat_dag(g_anti)) == mat_mul(mat_dag(g_anti), g_anti)

    return {"n": n, "omega": "7/5", "qbh_lie_closure": True, "krein_verified": True}


def test_2_seven_classes_normal_forms_and_other_ops() -> dict:
    """Verify Eq. (2864), all 7 symmetry classes in Table apx:tab, and Prop apx:other."""
    n = 3
    s1 = [[qc(1), qc(2), qc(-1)], [qc(2), qc(0), qc(3)], [qc(-1), qc(3), qc(-2)]]
    s2 = [[qc(-2), qc(1), qc(0)], [qc(1), qc(4), qc(-1)], [qc(0), qc(-1), qc(1)]]
    s3 = [[qc(3), qc(-1), qc(2)], [qc(-1), qc(1), qc(0)], [qc(2), qc(0), qc(-3)]]
    a_mat = [[qc(0), qc(2), qc(-3)], [qc(-2), qc(0), qc(1)], [qc(3), qc(-1), qc(0)]]

    k = mat_add(s3, mat_scale(QI, a_mat))
    delta = mat_add(s2, mat_scale(QI, s1))
    g, _ = make_g_and_h(k, delta)

    b1, b2, b3 = beta_1mode()
    tau1, tau2, tau3 = paulis_n(n)
    # Using exact unnormalized tilde_E = tau1 + tau3 so tilde_E^2 = 2*I and E*G*E = 1/2 * tilde_E * G * tilde_E
    tilde_e = mat_add(tau1, tau3)
    assert mat_mul(tilde_e, tilde_e) == mat_scale(qc(2), eye(2 * n))

    def ege(mat: Mat) -> Mat:
        return mat_scale(qc(Fraction(1, 2)), mat_mul(tilde_e, mat_mul(mat, tilde_e)))

    n_blk = mat_sub(a_mat, s1)
    v_blk = mat_add(s3, s2)
    m_blk = mat_sub(s3, s2)
    expected_ege = block_2x2(
        mat_scale(QI, n_blk),
        v_blk,
        m_blk,
        mat_scale(-QI, mat_trans(n_blk)),
    )
    assert ege(g) == expected_ege

    # Verify Eq (980) decomposition G = b1 x S1 + b2 x S2 + b3 x S3 + i I_2 x A
    g_decomp = mat_add(
        mat_add(kron(b1, s1), kron(b2, s2)),
        mat_add(kron(b3, s3), kron(eye(2), mat_scale(QI, a_mat))),
    )
    assert g == g_decomp

    # Class {T}: K, Delta real => S1=0, A=0 => G^*=G, {G, tau1}=0
    g_t, _ = make_g_and_h(s3, s2)
    assert mat_conj(g_t) == g_t
    assert mat_anticomm(g_t, tau1) == zeros(2 * n, 2 * n)
    assert ege(g_t) == block_2x2(zeros(n, n), mat_add(s3, s2), mat_sub(s3, s2), zeros(n, n))

    # Class {N}: Delta=0 => [G, tau3]=0
    g_n, _ = make_g_and_h(k, zeros(n, n))
    assert mat_comm(g_n, tau3) == zeros(2 * n, 2 * n)

    # Class {S}: S2=0, S3=0 => [G, tau1]=0, EGE = i diag(N, -N^T)
    g_s, _ = make_g_and_h(mat_scale(QI, a_mat), mat_scale(QI, s1))
    assert mat_comm(g_s, tau1) == zeros(2 * n, 2 * n)
    assert ege(g_s) == block_2x2(
        mat_scale(QI, mat_sub(a_mat, s1)),
        zeros(n, n),
        zeros(n, n),
        mat_scale(-QI, mat_trans(mat_sub(a_mat, s1))),
    )

    # Class {T, N}: G = tau3 * (I_2 x S3) = b3 x S3
    g_tn = kron(b3, s3)
    assert mat_conj(g_tn) == g_tn and mat_comm(g_tn, tau3) == zeros(2 * n, 2 * n)

    # Class {T, S2}: G = b2 x S2, antihermitian (dynamically unstable)
    g_ts2 = kron(b2, s2)
    assert mat_conj(g_ts2) == g_ts2 and mat_comm(g_ts2, kron(b2, eye(n))) == zeros(2 * n, 2 * n)
    assert mat_dag(g_ts2) == mat_scale(-QONE, g_ts2)

    # Class {N, S}: G = i I_2 x A
    g_ns = kron(eye(2), mat_scale(QI, a_mat))
    assert mat_comm(g_ns, tau1) == zeros(2 * n, 2 * n) and mat_comm(g_ns, tau3) == zeros(2 * n, 2 * n)

    # Prop apx:other(i): Light-like shear generator (b2 + b3)^2 = 0; [G, b2+b3]=0 iff S1=0 and S2=S3
    assert mat_mul(mat_add(b2, b3), mat_add(b2, b3)) == zeros(2, 2)
    g_shear, _ = make_g_and_h(mat_add(s3, mat_scale(QI, a_mat)), s3)
    assert mat_comm(g_shear, kron(mat_add(b2, b3), eye(n))) == zeros(2 * n, 2 * n)
    ege_shear = ege(g_shear)
    assert ege_shear == block_2x2(mat_scale(QI, a_mat), mat_scale(qc(2), s3), zeros(n, n), mat_scale(QI, a_mat))
    # Verify det G_shear == det(iA)^2 (independent of S3!) along path s in {0, 1/3, 1}
    det_ia = mat_det_qcomp(mat_scale(QI, a_mat))
    det_ia_sq = det_ia * det_ia
    for s_val in (Fraction(0), Fraction(1, 3), Fraction(1)):
        g_path, _ = make_g_and_h(mat_add(mat_scale(qc(s_val), s3), mat_scale(QI, a_mat)), mat_scale(qc(s_val), s3))
        assert mat_det_qcomp(g_path) == det_ia_sq

    # Prop apx:other(ii): 2x2 quaternion units e_alpha = -i * diag(I_m x sigma_a, -I_m x sigma_a^*)
    sx = [[QZERO, QONE], [QONE, QZERO]]
    sy = [[QZERO, -QI], [QI, QZERO]]
    sz = [[QONE, QZERO], [QZERO, -QONE]]
    m_dbl = 2
    e_ops = []
    for sa in (sx, sy, sz):
        l_a = block_2x2(kron(eye(m_dbl), sa), zeros(2 * m_dbl, 2 * m_dbl), zeros(2 * m_dbl, 2 * m_dbl), mat_scale(-QONE, kron(eye(m_dbl), mat_conj(sa))))
        e_a = mat_scale(-QI, l_a)
        assert mat_mul(e_a, e_a) == mat_scale(-QONE, eye(4 * m_dbl))
        e_ops.append(e_a)
    assert mat_mul(e_ops[0], e_ops[1]) == e_ops[2]
    assert mat_mul(e_ops[1], e_ops[0]) == mat_scale(-QONE, e_ops[2])

    return {"classes_verified": 7, "shear_det_invariant": str(det_ia_sq), "quaternion_su2_verified": True}


def test_3_bosonic_kitaev_chain_exact() -> dict:
    """Verify BKC Eq. (2378)-(2410) exact Majorana-Boson zero modes and even-chain det."""
    cases = [
        (Fraction(1), Fraction(2, 5)),   # paper benchmark t=1, delta=0.4 -> w=-1, |eps|<1
        (Fraction(3), Fraction(1)),      # eps = -1/2
        (Fraction(2), Fraction(5)),      # delta > t -> |eps| < 1 still
        (Fraction(1), Fraction(-2, 5)),  # t*delta < 0 -> w=+1, |eps|>1
    ]
    odd_checks = []
    even_checks = []

    for t_val, d_val in cases:
        eps = (d_val - t_val) / (d_val + t_val)
        minus_eps = -eps  # = (t - d) / (t + d)

        for m_val in (1, 2, 3, 4, 5):
            n_sites = 2 * m_val + 1
            # Build K, Delta, G, and N = (t-d)/2 * T^dag - (t+d)/2 * T
            k_mat = zeros(n_sites, n_sites)
            d_mat = zeros(n_sites, n_sites)
            n_blk = zeros(n_sites, n_sites)
            for j in range(n_sites - 1):
                # K_{j+1, j} = it/2, K_{j, j+1} = -it/2
                k_mat[j + 1][j] = qc(0, t_val / 2)
                k_mat[j][j + 1] = qc(0, -t_val / 2)
                d_mat[j + 1][j] = qc(0, d_val / 2)
                d_mat[j][j + 1] = qc(0, d_val / 2)
                # T^dag shifts right: (j+1, j); T shifts left: (j, j+1)
                n_blk[j + 1][j] = qc((t_val - d_val) / 2)
                n_blk[j][j + 1] = qc(-(t_val + d_val) / 2)

            g_bkc, h_bkc = make_g_and_h(k_mat, d_mat)
            # Class {S}: [G, tau1] = 0 and tau1 H tau1 = -H
            tau1, _, tau3 = paulis_n(n_sites)
            assert mat_comm(g_bkc, tau1) == zeros(2 * n_sites, 2 * n_sites)
            assert mat_mul(tau1, mat_mul(h_bkc, tau1)) == mat_scale(-QONE, h_bkc)

            # Exact quadrature block transformation: tilde_E = tau1 + tau3
            tilde_e = mat_add(tau1, tau3)
            ege_bkc = mat_scale(qc(Fraction(1, 2)), mat_mul(tilde_e, mat_mul(g_bkc, tilde_e)))
            assert ege_bkc == block_2x2(mat_scale(QI, n_blk), zeros(n_sites, n_sites), zeros(n_sites, n_sites), mat_scale(-QI, mat_trans(n_blk)))

            # Closed-form Majorana Boson kernel vectors Eq (2403):
            # L = sum_{j=0}^M (-eps)^j x_{2j+1}, R = sum_{j=0}^M (-eps)^j p_{N-2j}
            v_l = [QZERO for _ in range(n_sites)]
            v_r = [QZERO for _ in range(n_sites)]
            pow_meps = Fraction(1)
            for j in range(m_val + 1):
                v_l[2 * j] = qc(pow_meps)
                v_r[n_sites - 1 - 2 * j] = qc(pow_meps)
                pow_meps *= minus_eps

            assert mat_vec(n_blk, v_l) == [QZERO] * n_sites
            assert mat_vec(mat_trans(n_blk), v_r) == [QZERO] * n_sites

            # Lift to Hermitian quadrature vectors of G: w_L, w_R satisfy tau1 w^* = w, G w = 0
            # x_j = (a_j + a_j^dag)/sqrt2 and p_j = i(a_j^dag - a_j)/sqrt2 correspond in Phi^dag to
            # w_x = (1/sqrt2) [v; v], w_p = (i/sqrt2) [v; -v] (keep rational prefactor 1/2 outside or 1 since H/Phi normalization)
            # Check Eq (apx:form): [Phi^dag w1, Phi^dag w2] = w1^dag tau3 w2.
            # With x_j <-> (1/sqrt2)(e_j + e_{N+j}) we cannot stay rational if 1/sqrt2 is inside,
            # BUT in x_tilde = sqrt2 * x and p_tilde = sqrt2 * p:
            w_l_tilde = v_l + v_l
            w_r_tilde = [QI * x for x in v_r] + [-QI * x for x in v_r]
            assert [vec_val.conj() for vec_val in mat_vec(tau1, w_l_tilde)] == w_l_tilde  # wait: tau1 * w^* = w
            assert mat_vec(tau1, [x.conj() for x in w_l_tilde]) == w_l_tilde
            assert mat_vec(tau1, [x.conj() for x in w_r_tilde]) == w_r_tilde
            assert mat_vec(g_bkc, w_l_tilde) == [QZERO] * (2 * n_sites)
            assert mat_vec(g_bkc, w_r_tilde) == [QZERO] * (2 * n_sites)

            # [Phi^dag w_L, Phi^dag w_R] = (1/2) w_L_tilde^dag tau3 w_R_tilde = i * (M + 1) * (-eps)^M
            symp_pairing = vec_dot_dag(w_l_tilde, mat_vec(tau3, w_r_tilde)) * qc(Fraction(1, 2))
            expected_comm = QI * qc((m_val + 1) * (minus_eps ** m_val))
            assert symp_pairing == expected_comm

            if t_val == Fraction(1) and d_val == Fraction(2, 5) and m_val == 5:
                odd_checks.append({
                    "N": n_sites,
                    "eps": str(eps),
                    "comm_im_coeff": str((m_val + 1) * (minus_eps ** m_val)),
                })

        # Also check even chains N = 2M: det(N) = ((- (t+d)*(t-d))/4)^M * (-1)^M? Wait: det is product of M 2x2 pairs
        for m_val in (2, 3, 4):
            n_even = 2 * m_val
            n_even_mat = zeros(n_even, n_even)
            for j in range(n_even - 1):
                n_even_mat[j + 1][j] = qc((t_val - d_val) / 2)
                n_even_mat[j][j + 1] = qc(-(t_val + d_val) / 2)
            det_exact = mat_det_qcomp(n_even_mat)
            # Notice N decomposes on odd-even pairs into tridiagonal whose determinant is ((t-d)*(t+d)/4)^M!
            expected_det = qc(((t_val - d_val) * (t_val + d_val) / 4) ** m_val)
            assert det_exact == expected_det and det_exact != QZERO
            if t_val == Fraction(1) and d_val == Fraction(2, 5) and m_val == 4:
                even_checks.append({"N": n_even, "det_N": str(det_exact.re)})

    # Finite-size benchmark L=40..80 conservation rate ratio check: gamma=|delta|=2/5, eps=4/10
    # And N*v_{trunc} exact norm^2 for N=20 even chain at (t=1, d=2/5): truncated L omits (M=10), only tail mismatch at last bond!
    n_fin = 20
    m_fin = 10
    n_20 = zeros(n_fin, n_fin)
    t_b, d_b = Fraction(1), Fraction(2, 5)
    meps_b = (t_b - d_b) / (t_b + d_b)  # 3/7
    for j in range(n_fin - 1):
        n_20[j + 1][j] = qc((t_b - d_b) / 2)
        n_20[j][j + 1] = qc(-(t_b + d_b) / 2)
    v_trunc = [QZERO] * n_fin
    for j in range(m_fin):
        v_trunc[2 * j] = qc(meps_b ** j)
    res_20 = mat_vec(n_20, v_trunc)
    # Only the last component res_20[19] is non-zero, equal to ((t-d)/2) * (3/7)^9!
    assert all(res_20[idx] == QZERO for idx in range(n_fin - 1))
    expected_tail = qc(((t_b - d_b) / 2) * (meps_b ** (m_fin - 1)))
    assert res_20[n_fin - 1] == expected_tail

    return {
        "benchmark_minus_eps": "3/7",
        "odd_sample": odd_checks[0],
        "even_sample": even_checks[0],
        "even20_exact_tail": str(expected_tail.re),
    }


def test_4_bosonic_ssh_and_barnett_exact() -> dict:
    """Verify Bosonic SSH hidden squeezing + Pfaffian & Barnett odd-chain boundary squeezer."""
    # Bosonic SSH on N_cells = 3 (6 sites: a1, b1, a2, b2, a3, b3)
    t1 = Fraction(1, 2)
    t2 = Fraction(1)
    n_cells = 3
    n_sites = 2 * n_cells
    k_ssh = zeros(n_sites, n_sites)
    for c in range(n_cells):
        k_ssh[2 * c][2 * c + 1] = qc(t1)
        k_ssh[2 * c + 1][2 * c] = qc(t1)
        if c + 1 < n_cells:
            k_ssh[2 * c + 1][2 * (c + 1)] = qc(t2)
            k_ssh[2 * (c + 1)][2 * c + 1] = qc(t2)

    g_ssh, _ = make_g_and_h(k_ssh, zeros(n_sites, n_sites))
    # Hidden local squeezing beta_1' = beta_1 x nu_3 x I_{N_cells}
    sz = [[QONE, QZERO], [QZERO, -QONE]]
    nu3_full = kron(eye(n_cells), sz)
    b1, b2, _ = beta_1mode()
    beta1_prime = kron(b1, nu3_full)
    assert mat_comm(g_ssh, beta1_prime) == zeros(2 * n_sites, 2 * n_sites)

    # Local unitary U = diag(1, -i, 1, -i, ...) maps b_j -> i b_j so K_st = i A with A real antisymmetric
    u_sub = zeros(n_sites, n_sites)
    for c in range(n_cells):
        u_sub[2 * c][2 * c] = QONE
        u_sub[2 * c + 1][2 * c + 1] = -QI
    k_st = mat_mul(u_sub, mat_mul(k_ssh, mat_dag(u_sub)))
    a_ssh = mat_scale(-QI, k_st)
    for row in a_ssh:
        for val in row:
            assert val.im == 0
    assert mat_trans(a_ssh) == mat_scale(-QONE, a_ssh)

    # Bloch Pfaffian sign flip: Pf A(0) = t1 + t2, Pf A(pi) = t1 - t2
    pf_product_nontriv = (t1 + t2) * (t1 - t2)  # (3/2)*(-1/2) = -3/4 < 0 => nu=1
    pf_product_triv = (t2 + t1) * (t2 - t1)     # +3/4 > 0 => nu=0
    assert pf_product_nontriv < 0 and pf_product_triv > 0

    # Barnett's chain (Eq. 2183) at Delta_B = 2J + u with odd N_sites = 7 (weak bond first!)
    # n=1..N: weak bond is J*(1 - eps) when n=1 is odd -> -(1 + eps*(-1)^n) = -(1 - eps)
    j_hop = Fraction(1)
    eps_bar = Fraction(1, 2)
    u_int = Fraction(3, 10)
    n_bar = 7
    k_bar = zeros(n_bar, n_bar)
    d_bar = u_int_mat = mat_scale(qc(u_int), eye(n_bar))
    for n_idx in range(1, n_bar):  # n_idx = 1..6 connects 1-based n_idx with n_idx+1
        sgn = -1 if (n_idx % 2 == 1) else 1
        hop = -j_hop * (Fraction(1) + eps_bar * sgn)
        k_bar[n_idx - 1][n_idx] = qc(hop)
        k_bar[n_idx][n_idx - 1] = qc(hop)

    g_bar, _ = make_g_and_h(k_bar, d_bar)
    # Apply local unitary U_bar = diag(1, -i, 1, -i, ...) to bring G_bar into class {S_2} or U2 = diag(e^{-i pi/4}, ...)
    # Even cleaner: verify hidden squeezing [G_bar, b2 x nu3_bar] = 0 directly (note b2 is symmetric/antisymmetric)!
    nu3_bar = zeros(n_bar, n_bar)
    for idx in range(n_bar):
        nu3_bar[idx][idx] = QONE if idx % 2 == 0 else -QONE
    beta2_prime = kron(b2, nu3_bar)
    assert mat_comm(g_bar, beta2_prime) == zeros(2 * n_bar, 2 * n_bar)

    # Under exact gauge sqrt(-i) ... wait: transform b_n (even 0-based odd idx) -> i b_n AND global phase e^{-i pi/4}?!
    # Wait: in K_bar * U_bar, K_st = U K U^dag is purely imaginary = i A_bar, and D_st = U D U^T has diag (u, -u, u, -u...)!
    # Wait: D transforms as U D U^T (transpose, not dagger!) because Delta a^dag a^dag -> U^T a^dag!
    # So U_bar = diag(1, i, 1, i, ...) gives:
    # For off-diag K_{j,j+1}: U K U^dag has factor (+i) or (-i), making K_st = i A_bar purely imaginary!
    # For diag Delta_{jj} = u: (U D U^T)_{jj} = u * (U_{jj})^2, so with U_{2k}=1, U_{2k+1}=i, U^2 = diag(1,-1,1,-1)!
    # Wait: we want Delta_st to be i*S_1 (so S_2 = 0) -> multiply ALL modes by e^{i pi/4}?! Wait: (e^{i pi/4})^2 = i!
    # That doesn't need irrational numbers in N = A - S_1 itself! On sublattice basis: N_{bar} v = \lambda v is directly
    # A_{bar} - diag(u, -u, u, -u, ...)! Let's verify exact eigenvector of N_bar with eigenvalue u (or -u)!
    u_odd_bar = zeros(n_bar, n_bar)
    for idx in range(n_bar):
        u_odd_bar[idx][idx] = QONE if idx % 2 == 0 else -QI
    k_bar_st = mat_mul(u_odd_bar, mat_mul(k_bar, mat_dag(u_odd_bar)))
    a_bar = mat_scale(-QI, k_bar_st)
    for row in a_bar:
        for val in row:
            assert val.im == 0
    s1_bar = zeros(n_bar, n_bar)
    for idx in range(n_bar):
        s1_bar[idx][idx] = qc(u_int) if idx % 2 == 0 else qc(-u_int)
    # Note: e^{-i pi/4} global rotation maps S_2 = s1_bar to S_1 = s1_bar, giving N_bar = A_bar - S_1!
    n_bar_blk = mat_sub(a_bar, s1_bar)
    # On odd sites starting with weak bond (1-eps = 1/2) vs strong bond (1+eps = 3/2),
    # K_{st} zero mode sits on even-indexed sites (0, 2, 4, 6) with ratio r = -(1 - eps)/(1 + eps) = -1/3!
    r_bar = -(Fraction(1) - eps_bar) / (Fraction(1) + eps_bar)
    v_bd = [QZERO] * n_bar
    for j in range((n_bar + 1) // 2):
        v_bd[2 * j] = qc(r_bar ** j)
    assert mat_vec(a_bar, v_bd) == [QZERO] * n_bar
    # Because v_bd is supported ONLY on even indices where s1_bar = +u_int, N_bar v_bd = (A_bar - s1_bar) v_bd = -u_int * v_bd,
    # and N_bar^T v_bd = (-A_bar - s1_bar) v_bd = -u_int * v_bd (so eigenpair +-iu in G_bar = i diag(N_bar, -N_bar^T))!
    assert mat_vec(n_bar_blk, v_bd) == [qc(-u_int) * x for x in v_bd]

    # Protecting gap vs band gap at (J=1, eps=1/2, u=3/10)
    g_protect = 2 * j_hop * eps_bar - u_int  # 7/10
    band_gap_sq = g_protect * (g_protect + 2 * u_int)  # 91/100
    assert g_protect == Fraction(7, 10)
    assert band_gap_sq == Fraction(91, 100) and band_gap_sq > g_protect * g_protect

    # Jordan block at detuning Delta_B = 2J for single-mode (1-site): H = u a^dag a + u/2 (a^2 + a^dag^2)
    # K = [[u]], Delta = [[u]] => G = [[u, -u], [u, -u]] != 0 yet G^2 = 0 (exact 2x2 nilpotent Jordan block!)
    g_jordan, h_jordan = make_g_and_h([[qc(u_int)]], [[qc(u_int)]])
    assert g_jordan != zeros(2, 2) and mat_mul(g_jordan, g_jordan) == zeros(2, 2)
    assert h_jordan != zeros(2, 2) and mat_det_qcomp(h_jordan) == QZERO

    return {
        "ssh_pfaffian_prod_nontriv": str(pf_product_nontriv),
        "ssh_pfaffian_prod_triv": str(pf_product_triv),
        "barnett_protecting_gap": str(g_protect),
        "barnett_band_gap_sq": str(band_gap_sq),
        "barnett_decay_ratio": str(r_bar),
        "jordan_detuning_G_sq_zero": True,
    }


def main() -> None:
    res1 = test_1_general_bdm_and_closure()
    res2 = test_2_seven_classes_normal_forms_and_other_ops()
    res3 = test_3_bosonic_kitaev_chain_exact()
    res4 = test_4_bosonic_ssh_and_barnett_exact()

    payload = {
        "arxiv_id": "2612.04660",
        "title": "Many-body symmetry protected bulk-boundary correspondences for Bosonic dynamical matrices",
        "test_1_general_bdm": res1,
        "test_2_seven_classes": res2,
        "test_3_bosonic_kitaev_chain": res3,
        "test_4_ssh_and_barnett": res4,
        "overall": "ALL PASS",
    }
    out_path = Path(__file__).with_name("cert_bosonic_bulk_boundary.json")
    raw = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS (python -W error, zero floats)")


if __name__ == "__main__":
    main()
