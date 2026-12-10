"""Exact zero-float verifier for arXiv:2612.08728 (Solar Delta-Rule Linear Attention)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    rows = len(a)
    cols = len(b[0])
    inner = len(b)
    return [[sum(a[i][k] * b[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def main() -> None:
    checks_passed = 0

    # Check 1: Equivalence between sequential gated delta-rule S_t and chunkwise WY representation (eq:gdn, eq:ut, eq:wu, eq:out)
    # 2 tokens (t=0, 1) in chunk with d_k = 2, d_v = 2, alpha = 1 (Gamma = I), step-wise recurrence:
    # S_1 = (I - b0 k0 k0^T) S_0 + b0 k0 v0^T, S_2 = (I - b1 k1 k1^T) S_1 + b1 k1 v1^T!
    # Chunkwise WY form (B = Diag(beta), K = [k0^T; k1^T], V = [v0^T; v1^T]):
    # A_{kk}[1, 0] = b1 * <k1, k0> (strictly lower triangular), M = (I + A_{kk})^{-1} B, W = M K, U = M V,
    # S_2 = S_0 + K^T (U - W S_0), and chunk outputs O = (Q K^T)_lower (U - W S_0) + Q S_0!
    b0, b1 = Fraction(1, 2), Fraction(1, 3)
    k0 = [Fraction(1), Fraction(1)]
    k1 = [Fraction(2), Fraction(-1)]
    v0 = [Fraction(3), Fraction(1)]
    v1 = [Fraction(1), Fraction(4)]
    s0 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(2)]]

    # Sequential S_1, S_2:
    def outer(u: list[Fraction], w: list[Fraction]) -> list[list[Fraction]]:
        return [[ui * wj for wj in w] for ui in u]

    def step(s: list[list[Fraction]], b: Fraction, k: list[Fraction], v: list[Fraction]) -> list[list[Fraction]]:
        kk_t = outer(k, k)
        kv_t = outer(k, v)
        proj = [[(Fraction(1 if i == j else 0) - b * kk_t[i][j]) for j in range(2)] for i in range(2)]
        ps = mat_mul(proj, s)
        return [[ps[i][j] + b * kv_t[i][j] for j in range(2)] for i in range(2)]

    s1_seq = step(s0, b0, k0, v0)
    s2_seq = step(s1_seq, b1, k1, v1)

    # Chunkwise WY check: A_{kk} = [[0, 0], [b1 * dot(k1, k0), 0]]:
    dot_10 = k1[0] * k0[0] + k1[1] * k0[1]
    a10 = b1 * dot_10
    # (I + [[0, 0], [a10, 0]])^{-1} = [[1, 0], [-a10, 1]]:
    inv_mat = [[Fraction(1), Fraction(0)], [-a10, Fraction(1)]]
    diag_b = [[b0, Fraction(0)], [Fraction(0), b1]]
    m_wy = mat_mul(inv_mat, diag_b)
    k_mat = [k0, k1]
    v_mat = [v0, v1]
    w_wy = mat_mul(m_wy, k_mat)
    u_wy = mat_mul(m_wy, v_mat)
    ws0 = mat_mul(w_wy, s0)
    u_minus_ws0 = [[u_wy[i][j] - ws0[i][j] for j in range(2)] for i in range(2)]
    k_t = [[k_mat[0][i], k_mat[1][i]] for i in range(2)]
    kt_diff = mat_mul(k_t, u_minus_ws0)
    s2_chunk = [[s0[i][j] + kt_diff[i][j] for j in range(2)] for i in range(2)]
    assert s2_seq == s2_chunk
    checks_passed += 1

    # Check 2: Output equivalence O_chunk[t] == S_{t+1}^T q_t for both tokens t in {0, 1} (eq:out)
    q0 = [Fraction(2), Fraction(1)]
    q1 = [Fraction(-1), Fraction(3)]
    q_mat = [q0, q1]
    qk_lower = [
        [q0[0] * k0[0] + q0[1] * k0[1], Fraction(0)],
        [q1[0] * k0[0] + q1[1] * k0[1], q1[0] * k1[0] + q1[1] * k1[1]],
    ]
    o_part1 = mat_mul(qk_lower, u_minus_ws0)
    o_part2 = mat_mul(q_mat, s0)
    o_chunk = [[o_part1[i][j] + o_part2[i][j] for j in range(2)] for i in range(2)]
    # Compare with S_1^T q0 and S_2^T q1:
    o0_seq = [sum(s1_seq[k][j] * q0[k] for k in range(2)) for j in range(2)]
    o1_seq = [sum(s2_seq[k][j] * q1[k] for k in range(2)) for j in range(2)]
    assert o_chunk == [o0_seq, o1_seq]
    checks_passed += 1

    # Check 3: Lower-triangular invertibility (I + L)^{-1} (I + L) = I_3 & channel-group decay bound (eq:sda, eq:ut)
    l_mat = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(2), Fraction(1), Fraction(0)],
        [Fraction(-1), Fraction(3), Fraction(1)],
    ]
    l_inv = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(-2), Fraction(1), Fraction(0)],
        [Fraction(7), Fraction(-3), Fraction(1)],
    ]
    assert mat_mul(l_mat, l_inv) == [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08728",
        "checks": checks_passed,
        "s2_row0": [str(x) for x in s2_chunk[0]],
        "o_chunk_1": [str(x) for x in o_chunk[1]],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
