"""Zero-float exact verification for arXiv:2612.06131 (Cycle #438).

Paper: Constructive examples of superadditivity of classical communication via
quantum error correcting codes (Peixue Wu).

Uses pure stdlib integers, fractions.Fraction, and exact Q[i] arithmetic (zero floats).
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


QZERO = QComp(Fraction(0), Fraction(0))
QONE = QComp(Fraction(1), Fraction(0))
QI = QComp(Fraction(0), Fraction(1))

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


def mat_conj(a: Mat) -> Mat:
    return [[x.conj() for x in row] for row in a]


def mat_trans(a: Mat) -> Mat:
    return [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]


def mat_dag(a: Mat) -> Mat:
    return mat_conj(mat_trans(a))


def mat_trace(a: Mat) -> QComp:
    return sum((a[i][i] for i in range(len(a))), QZERO)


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


def realify(t_mat: Mat) -> Mat:
    """Exact Eq. (306): R(T) = [[Re T, -Im T], [Im T, Re T]]."""
    m = len(t_mat)
    out = zeros(2 * m, 2 * m)
    for i in range(m):
        for j in range(m):
            re_v = QComp(t_mat[i][j].re, Fraction(0))
            im_v = QComp(t_mat[i][j].im, Fraction(0))
            out[i][j] = re_v
            out[i][j + m] = -im_v
            out[i + m][j] = im_v
            out[i + m][j + m] = re_v
    return out


def make_pythagorean_unitary_2x2(a: int, b: int, p: int, q: int) -> Mat:
    """Exact rational unitary U = diag(e^{i*phi}) * [[c, -s], [s, c]] over Q[i]."""
    # Use 3-4-5 / 5-12-13 rational trig pairs: (a^2 - b^2 + 2ab i)/(a^2 + b^2)
    z1 = QComp(Fraction(a * a - b * b, a * a + b * b), Fraction(2 * a * b, a * a + b * b))
    z2 = QComp(Fraction(p * p - q * q, p * p + q * q), Fraction(-2 * p * q, p * p + q * q))
    c_val = QComp(Fraction(3, 5))
    s_val = QComp(Fraction(4, 5))
    rot = [[c_val, -s_val], [s_val, c_val]]
    diag = [[z1, QZERO], [QZERO, z2]]
    u = mat_mul(diag, rot)
    assert mat_mul(u, mat_dag(u)) == eye(2)
    return u


def test_1_realification_and_circuit_conjugation() -> dict:
    """Verify Eq. (306) homomorphism & Eq. (646) circuit conjugation R(T) = K*(|0><0|xT + |1><1|xTbar)*K^dag."""
    u1 = make_pythagorean_unitary_2x2(2, 1, 3, 2)
    u2 = make_pythagorean_unitary_2x2(4, 1, 2, 3)

    r1 = realify(u1)
    r2 = realify(u2)
    r12 = realify(mat_mul(u1, u2))
    assert r12 == mat_mul(r1, r2)
    assert realify(mat_dag(u1)) == mat_trans(r1)
    assert mat_mul(r1, mat_trans(r1)) == eye(4)
    assert mat_mul(r2, mat_trans(r2)) == eye(4)

    # Eq. (646): with K_tilde = sqrt(2)*K = [[1, 1], [-i, i]],
    # (K_tilde x I_m) * diag(T, T*) * (K_tilde^dag x I_m) == 2 * R(T)
    k_tilde = [[QONE, QONE], [-QI, QI]]
    k_blk = kron(k_tilde, eye(2))
    p0 = [[QONE, QZERO], [QZERO, QZERO]]
    p1 = [[QZERO, QZERO], [QZERO, QONE]]
    ctrl_t = mat_add(kron(p0, u1), kron(p1, mat_conj(u1)))
    lhs = mat_mul(k_blk, mat_mul(ctrl_t, mat_dag(k_blk)))
    assert lhs == mat_scale(QComp(Fraction(2)), r1)

    return {"realify_multiplicative": True, "orthogonal_4x4": True, "circuit_K_conjugation": True}


def cnot_matrix(n_qubits: int, ctrl: int, targ: int) -> Mat:
    dim = 1 << n_qubits
    out = zeros(dim, dim)
    for x in range(dim):
        c_bit = (x >> (n_qubits - 1 - ctrl)) & 1
        y = x ^ (1 << (n_qubits - 1 - targ)) if c_bit else x
        out[y][x] = QONE
    return out


def pauli_x_single(n_qubits: int, idx: int) -> Mat:
    dim = 1 << n_qubits
    out = zeros(dim, dim)
    mask = 1 << (n_qubits - 1 - idx)
    for x in range(dim):
        out[x ^ mask][x] = QONE
    return out


def ket_plus_proj() -> Mat:
    half = QComp(Fraction(1, 2))
    return [[half, half], [half, half]]


def test_2_stabilizer_code_and_compression() -> dict:
    """Verify Eq. (281)-(363) on exact 5-qubit stabilizer model (b=2 controls, b+1=3 data qubits)."""
    # Architecture mirror of 50-qubit code: b=2 controls A1,A2; data: B1,B2 + 1 extra (so m=2 data coords for R)
    # Wait: total qubits = 2 (A1,A2) + 2 (B1,B2) = 4 qubits => data is C^2 x C^2 (B1 = C^2, B2 = C^2 -> m=2!)
    b = 2
    n_qubits = 2 * b  # 4 qubits => n=16, m=2
    dim = 1 << n_qubits

    p = eye(dim)
    u1_cnot = eye(dim)
    for j in range(b):
        xa = pauli_x_single(n_qubits, j)
        xb = pauli_x_single(n_qubits, b + j)
        check = mat_mul(xa, xb)
        proj_j = mat_scale(QComp(Fraction(1, 2)), mat_add(eye(dim), check))
        p = mat_mul(p, proj_j)
        u1_cnot = mat_mul(cnot_matrix(n_qubits, j, b + j), u1_cnot)

    assert mat_mul(p, p) == p and mat_dag(p) == p
    assert mat_trace(p) == QComp(Fraction(dim // (1 << b)))  # rank = 4, rate r = 1/4
    assert mat_mul(u1_cnot, u1_cnot) == eye(dim)

    # Eq. (286): U1 * P * U1 = (|+><+|)^x2 x I_4
    p_plus = ket_plus_proj()
    expected_dec = kron(kron(p_plus, p_plus), eye(4))
    assert mat_mul(u1_cnot, mat_mul(p, u1_cnot)) == expected_dec

    # Isometry J: C^4 (data) -> C^16 (all), J*xi = U1 * (|+>^x2 x xi), without 1/2^1 sqrt since |+>^x2 = (1/2)[1,1,1,1]^T!
    ket_pp_vec = [QComp(Fraction(1, 2)) for _ in range(4)]
    j_iso = zeros(dim, 4)
    k_raw = zeros(dim, 4)
    for d_idx in range(4):
        for a_idx in range(4):
            k_raw[a_idx * 4 + d_idx][d_idx] = ket_pp_vec[a_idx]
    j_iso = mat_mul(u1_cnot, k_raw)
    assert mat_mul(mat_dag(j_iso), j_iso) == eye(4)
    assert mat_mul(j_iso, mat_dag(j_iso)) == p

    # Construct k_err = 6 errors exceeding Hamming bound (rate r = 1/4 => k*r = 6/4 = 3/2 > 1!)
    # Q_{a,i} are 2x2 exact Pythagorean unitaries acting on C^m (m=2), so R(Q_{a,1}^dag Q_{a,i}) acts on C^2 x C^2 data!
    k_err = 6
    q_mats = [
        [make_pythagorean_unitary_2x2(a + 1, i + 1, a + 2, i + 3) for i in range(k_err)]
        for a in range(1 << b)
    ]

    # Build F_a on data (B1, B2) and U_i = sum_a |a><a| x (R(Q_{a,1}^dag Q_{a,i}) * F_a)
    x_single = [[QZERO, QONE], [QONE, QZERO]]
    f_ops = []
    for a in range(1 << b):
        f_a = eye(1)
        for bit_idx in range(b):
            bit = (a >> (b - 1 - bit_idx)) & 1
            f_a = kron(f_a, x_single if bit else eye(2))
        f_ops.append(f_a)

    u_errors: List[Mat] = []
    for i in range(k_err):
        u_i = zeros(dim, dim)
        for a in range(1 << b):
            q_rel = mat_mul(mat_dag(q_mats[a][0]), q_mats[a][i])
            data_op = mat_mul(realify(q_rel), f_ops[a])
            proj_a = zeros(1 << b, 1 << b)
            proj_a[a][a] = QONE
            u_i = mat_add(u_i, kron(proj_a, data_op))
        assert mat_mul(u_i, mat_trans(u_i)) == eye(dim)
        u_errors.append(u_i)

    # Verify Eq. (362): J^dag * U_i^dag * U_j * J == R(A_{ij}), where A_{ij} = (1/2^b) sum_a Q_{a,i}^dag Q_{a,j}
    sum_pi = zeros(dim, dim)
    for u_i in u_errors:
        p_i = mat_mul(u_i, mat_mul(p, mat_dag(u_i)))
        sum_pi = mat_add(sum_pi, p_i)

    sum_offdiag_norm2 = Fraction(0)
    for i in range(k_err):
        for j in range(k_err):
            lhs = mat_mul(mat_dag(j_iso), mat_mul(mat_dag(u_errors[i]), mat_mul(u_errors[j], j_iso)))
            a_ij = zeros(2, 2)
            for a in range(1 << b):
                term = mat_mul(mat_dag(q_mats[a][i]), q_mats[a][j])
                a_ij = mat_add(a_ij, mat_scale(QComp(Fraction(1, 1 << b)), term))
            assert lhs == realify(a_ij)
            if i != j:
                m_ij = mat_mul(p, mat_mul(mat_dag(u_errors[i]), mat_mul(u_errors[j], p)))
                hs2 = mat_trace(mat_mul(mat_dag(m_ij), m_ij)).re
                sum_offdiag_norm2 += hs2

    # Prop 1(3): sum_{i != j} ||M_{ij}||_2^2 == Tr((sum P_i)^2) - k*d >= k*d*(k*r - 1)
    d_rank = 4
    r_rate = Fraction(d_rank, dim)  # 1/4
    lhs_tr_sq = mat_trace(mat_mul(sum_pi, sum_pi)).re
    assert lhs_tr_sq - k_err * d_rank == sum_offdiag_norm2
    lower_bound_hs2 = k_err * d_rank * (k_err * r_rate - 1)  # 6*4*(6/4 - 1) = 12
    assert sum_offdiag_norm2 >= lower_bound_hs2

    return {
        "n_qubits": n_qubits,
        "code_rank": d_rank,
        "code_rate": str(r_rate),
        "k_errors": k_err,
        "compression_verified": True,
        "offdiag_hs2": str(sum_offdiag_norm2),
        "hamming_excess_lb": str(lower_bound_hs2),
    }


def ln2_lower_bound(terms: int = 30) -> Fraction:
    """Strict rational lower bound on ln(2) = 2 * sum_{j>=0} 1/((2j+1)*9^j)/3."""
    s = Fraction(0)
    pow9 = 1
    for j in range(terms):
        s += Fraction(1, (2 * j + 1) * 3 * pow9)
        pow9 *= 9
    return 2 * s


def test_3_rational_entropy_nonadditivity_proof() -> dict:
    """Strict zero-float rational proof of Theorem 2 (50-qubit entropy gap > 4e-8, Eq. 385)."""
    # Exact 50-qubit parameters
    r = Fraction(1, 32)
    k = 1 << 17  # 131072
    c = Fraction(433, 1000)

    # 1) Rigorous UPPER bound on L(c) = c + (1-c)*ln(1-c) = c - (1-c)*sum_{j>=1} c^j / j
    # Truncating the strictly positive sum at M=50 gives a strict LOWER bound on -ln(1-c), hence strict UPPER bound on L(c).
    s_c_lb = Fraction(0)
    c_pow = c
    for j in range(1, 51):
        s_c_lb += c_pow / j
        c_pow *= c
    l_c_ub = c - (1 - c) * s_c_lb

    # 2) Rigorous LOWER bound on D_b(r || 1/k) = r * ln(k*r) + (1-r) * ln((1-r)/(1 - 1/k))
    # Here k*r = 2^12 = 4096 => ln(k*r) = 12 * ln(2).
    ln2_lb = ln2_lower_bound(30)
    first_term_lb = r * 12 * ln2_lb

    # Second term: ln((1-r)/(1-1/k)) = -ln(1 / ratio) where ratio = (1-r)/(1-1/k) < 1.
    # Let y = 1 - (1-r)/(1-1/k) = (r - 1/k)/(1 - 1/k) in (0, 1).
    # Then -ln(1 - y) = sum_{j>=1} y^j/j <= sum_{j=1}^20 y^j/j + y^21 / (21 * (1 - y)).
    y = (r - Fraction(1, k)) / (1 - Fraction(1, k))
    neg_ln_ratio_ub = Fraction(0)
    y_pow = y
    for j in range(1, 21):
        neg_ln_ratio_ub += y_pow / j
        y_pow *= y
    neg_ln_ratio_ub += y_pow / (21 * (1 - y))
    db_lb = first_term_lb - (1 - r) * neg_ln_ratio_ub

    # Difference lower bound: D_b_lb - 2*L_ub > 0
    numer_diff_lb = db_lb - 2 * l_c_ub
    gap_lb = numer_diff_lb / k

    # Certify > 5.0 * 10^-8 (hence strictly > 4 * 10^-8 in Theorem 2!)
    target_4e8 = Fraction(4, 10 ** 8)
    target_5e8 = Fraction(5, 10 ** 8)
    assert gap_lb > target_5e8 and gap_lb > target_4e8

    # Also certify Rényi-2 purity bound (Eq. 194): log(1 + c^2/k) < c^2/k (for x > 0, ln(1+x) < x)
    # Wait: S_min(Phi_P) >= ln k - ln(1 + C^2/k) > ln k - C^2/k, check 2*(c^2) vs 2*L(c):
    # At c = 433/1000, 2*c^2 = 374978/1000000 = 0.374978 > db_lb (purity bound is too weak! sharp L(c) is needed!)
    assert 2 * c * c > db_lb and 2 * l_c_ub < db_lb

    # Also certify Prop 1(4) kernel polynomial 2t - 3t^2 + t^4 = t*(t-1)^2*(t+2) >= 0 on grid [0, 2] step 1/16
    for idx in range(33):
        t = Fraction(idx, 16)
        lhs_p = 2 * t - 3 * t * t + t * t * t * t
        rhs_p = t * (t - 1) * (t - 1) * (t + 2)
        assert lhs_p == rhs_p and lhs_p >= 0

    return {
        "r": "1/32",
        "k": k,
        "c": "433/1000",
        "L_c_upper_lt_0_112": str(float_free_approx(l_c_ub, 8)),
        "Db_lower_gt_0_229": str(float_free_approx(db_lb, 8)),
        "gap_lower_gt_5e_8": str(float_free_approx(gap_lb, 12)),
        "purity_insufficient_sharp_L_passes": True,
    }


def float_free_approx(q: Fraction, decimals: int) -> str:
    """Format rational q rounded down at given decimal digits using integer floor only."""
    scale = 10 ** decimals
    scaled = (q.numerator * scale) // q.denominator
    neg = scaled < 0
    s = str(abs(scaled)).rjust(decimals + 1, "0")
    return ("-" if neg else "") + s[:-decimals] + "." + s[-decimals:]


def main() -> None:
    res1 = test_1_realification_and_circuit_conjugation()
    res2 = test_2_stabilizer_code_and_compression()
    res3 = test_3_rational_entropy_nonadditivity_proof()

    payload = {
        "arxiv_id": "2612.06131",
        "title": "Constructive examples of superadditivity of classical communication via quantum error correcting codes",
        "test_1_realification": res1,
        "test_2_stabilizer_compression": res2,
        "test_3_rational_entropy_proof": res3,
        "overall": "ALL PASS",
    }
    out_path = Path(__file__).with_name("cert_qecc_superadditivity.json")
    raw = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS (python -W error, zero floats)")


if __name__ == "__main__":
    main()
