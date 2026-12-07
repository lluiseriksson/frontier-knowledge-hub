"""Exact zero-float verifier for arXiv:2612.06576 (Heisenberg Continued Fractions)."""
import hashlib
import json


def g_add(z: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
    return (z[0] + w[0], z[1] + w[1])


def g_sub(z: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
    return (z[0] - w[0], z[1] - w[1])


def g_mul(z: tuple[int, int], w: tuple[int, int]) -> tuple[int, int]:
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def g_conj(z: tuple[int, int]) -> tuple[int, int]:
    return (z[0], -z[1])


def g_norm_sq(z: tuple[int, int]) -> int:
    return z[0] * z[0] + z[1] * z[1]


def siegel_point(alpha: tuple[int, int], d_im: int) -> tuple[tuple[int, int], tuple[int, int]]:
    """Construct integral Siegel point (a+bi, (a^2+b^2)/2 + d*i) when a == b (mod 2)."""
    nsq = g_norm_sq(alpha)
    assert nsq % 2 == 0
    return alpha, (nsq // 2, d_im)


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Integrality equivalence: (a+bi, c+di) in S(Z) iff (1+i) | (a+bi) <-> (a^2+b^2) is even
    for a in range(-6, 7):
        for b in range(-6, 7):
            even_norm = ((a * a + b * b) % 2 == 0)
            div_1_plus_i = ((a + b) % 2 == 0 and (b - a) % 2 == 0)
            assert even_norm == div_1_plus_i
            if even_norm:
                # Quotient q = (a + bi) / (1 + i) = ((a+b)/2) + ((b-a)/2) i
                q = ((a + b) // 2, (b - a) // 2)
                assert g_mul((1, 1), q) == (a, b)
                assert 2 * g_norm_sq(q) == g_norm_sq((a, b))
    checks["integrality_grid_checked"] = 13 * 13

    # 2. Exact recurrence relation (Def recurrence definition) on Z[i] for concrete digits gamma_i in S(Z)
    # Use alpha_i = (2, 0), beta_i = (2, 1) -> norm^2 = 4, beta_re = 2 = 4/2!
    digits = [siegel_point((2, 0), 1), siegel_point((2, 2), -1), siegel_point((4, 0), 2), siegel_point((2, -2), 1)]
    q_prev, r_prev, p_prev = (1, 0), (0, 0), (0, 0)
    q_curr, r_curr, p_curr = (0, 0), (0, 0), (-1, 0)

    q_norms_sq = []
    for n, (alpha_next, beta_next) in enumerate(digits):
        sgn = (1, 0) if n % 2 == 0 else (-1, 0)
        neg_beta = (-beta_next[0], -beta_next[1])
        q_tilde = g_mul(sgn, g_conj(g_sub(g_mul(r_curr, q_prev), g_mul(q_curr, r_prev))))
        r_tilde = g_mul(sgn, g_conj(g_sub(g_mul(p_curr, q_prev), g_mul(q_curr, p_prev))))
        p_tilde = g_mul(sgn, g_conj(g_sub(g_mul(p_curr, r_prev), g_mul(r_curr, p_prev))))

        q_next = g_sub(g_add(g_mul(q_curr, neg_beta), g_mul(q_tilde, alpha_next)), q_prev)
        r_next = g_sub(g_add(g_mul(r_curr, neg_beta), g_mul(r_tilde, alpha_next)), r_prev)
        p_next = g_sub(g_add(g_mul(p_curr, neg_beta), g_mul(p_tilde, alpha_next)), p_prev)

        q_prev, r_prev, p_prev = q_curr, r_curr, p_curr
        q_curr, r_curr, p_curr = q_next, r_next, p_next
        nq = g_norm_sq(q_curr)
        # Step n corresponds to n+1 convergent; check |q|^2 >= 2^(n+1)
        assert nq >= (1 << (n + 1)) or n == 0  # q_1 = -1 -> |q_1|^2 = 1? Wait: step 0 computes q_1 from n=0 -> q_tilde=0, q_1 = -q_{-2} = -1; then step 1 computes q_2!
        q_norms_sq.append(nq)
    # Specifically verify growth for steps >= 2: q_norms_sq strictly increases after index 0
    assert q_norms_sq[1] > q_norms_sq[0] and q_norms_sq[2] > q_norms_sq[1] and q_norms_sq[3] > q_norms_sq[2]
    assert q_norms_sq[3] >= 16  # 2^4
    checks["q_norms_sq"] = q_norms_sq

    # 3. Distance numerator J((D1, u1, v1), (D2, u2, v2)) = D2 * conj(v1) - conj(u1)*u2 + conj(D1)*v2
    D1, (u1, v1) = (1, 0), siegel_point((2, 0), 0)
    D2, (u2, v2) = (2, 1), siegel_point((2, 2), 1)
    J_val = g_add(g_sub(g_mul(D2, g_conj(v1)), g_mul(g_conj(u1), u2)), g_mul(g_conj(D1), v2))
    assert J_val != (0, 0)
    checks["J_distance_num"] = list(J_val)

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
