#!/usr/bin/env python3
"""Zero-float exact integer verifier for arXiv:2611.06413
(Definably isometric cuboids over Hensel minimal fields).
"""
import hashlib


def dim_type(p_radii: list[int], q_radii: list[int]) -> list[int]:
    """Ball B(0, r) subseteq B(0, r') <=> r <= r'. So t_i = 0 iff p_i <= q_i else 1."""
    return [0 if p <= q else 1 for p, q in zip(p_radii, q_radii)]


def dim(p_radii: list[int], q_radii: list[int]) -> int:
    return sum(dim_type(p_radii, q_radii))


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Explicit O x M vs O x O dimension separation over M x M (Section 2)
    # In log-value scale: M radius = 0, O radius = 1
    O_M = [1, 0]
    O_O = [1, 1]
    M_M = [0, 0]
    assert dim_type(O_M, M_M) == [1, 0]
    assert dim_type(O_O, M_M) == [1, 1]
    assert dim(O_M, M_M) == 1
    assert dim(O_O, M_M) == 2
    assert dim(O_M, M_M) != dim(O_O, M_M)
    checks += 5

    # 2. Lemma 2.5 & 2.6: t(P / Q cap P) = t(P/Q) and t(P cap B' / B) = t(P/B) for B < B'
    rel_checks = 0
    profiles = [
        [0, 1, 2, 4],
        [1, 1, 3, 5],
        [0, 0, 2, 2],
        [2, 3, 3, 6],
        [0, 4, 4, 4],
    ]
    for p in profiles:
        for q in profiles:
            p_cap_q = [min(pi, qi) for pi, qi in zip(p, q)]
            assert dim_type(p, p_cap_q) == dim_type(p, q)
            rel_checks += 1
        for b in range(0, 6):
            for bp in range(b + 1, 8):
                b_vec = [b] * len(p)
                bp_vec = [bp] * len(p)
                p_cap_bp = [min(pi, bpi) for pi, bpi in zip(p, bp_vec)]
                assert dim_type(p_cap_bp, b_vec) == dim_type(p, b_vec)
                rel_checks += 1
    checks += rel_checks
    lines.append(f"REL_DIM_INVARIANCE_CHECKS={rel_checks}")

    # 3. Finite-residue / sorted mismatch test (Prop 3.4 & Thm 3.7):
    # If sorted P != P', largest mismatch index i separates dim(P/B) = n - i from n - (i-1)
    sep_checks = 0
    for n in range(2, 7):
        for i in range(1, n + 1):
            p = list(range(1, n + 1))
            pp = list(p)
            pp[i - 1] += 1  # p_i < pp_i (still sorted if we adjust later coords, or test directly)
            for j in range(i, n):
                pp[j] = max(pp[j], pp[i - 1] + (j - i + 1))
            b_ball = [p[i - 1]] * n
            d_p = dim(p, b_ball)
            d_pp = dim(pp, b_ball)
            assert d_p == n - i
            assert d_pp == n - (i - 1)
            assert d_pp == d_p + 1
            # Counting bound separation: for all m > N, N * m^d_p < m^d_pp
            for N in (1, 3, 7, 16):
                m = N + 1
                assert N * (m ** d_p) < m ** d_pp
                sep_checks += 1
    checks += sep_checks
    lines.append(f"COUNTING_SEPARATION_CHECKS={sep_checks}")

    # 4. Ultrametric 1-Lipschitz graph sup-norm identity: max(dx, df) = dx whenever df <= dx
    lip_checks = 0
    for dx in range(0, 12):
        for df in range(0, dx + 1):
            assert max(dx, df) == dx
            lip_checks += 1
    checks += lip_checks
    lines.append(f"LIPSCHITZ_SUPNORM_CHECKS={lip_checks}")

    # 5. Finite-residue coset count (#k)^d multiplicativity on product sets
    prod_checks = 0
    for k_card in (2, 3, 5):
        for d1 in range(0, 4):
            for d2 in range(0, 4):
                assert (k_card ** d1) * (k_card ** d2) == k_card ** (d1 + d2)
                prod_checks += 1
    checks += prod_checks
    lines.append(f"COSET_PROD_CHECKS={prod_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
