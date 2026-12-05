"""Exact rational and Z[i] algebraic verification for arXiv:2611.35630."""

from fractions import Fraction
import hashlib
import json


def poly_lagrange_cs_identity() -> int:
    """Verify (sum w_i)(sum w_i x_i^2) - (sum w_i x_i)^2 = sum_{i<j} w_i w_j (x_i - x_j)^2."""
    checks = 0
    test_vectors = [
        ([1, 2, 3], [5, -2, 7]),
        ([2, 5, 1, 4], [0, 3, -6, 2]),
        ([Fraction(1, 3), Fraction(1, 2), Fraction(1, 6)], [Fraction(3, 4), Fraction(-1, 2), Fraction(5, 4)]),
        ([Fraction(2, 5), Fraction(3, 7), Fraction(1, 11)], [Fraction(-3, 2), Fraction(7, 5), Fraction(1, 3)]),
    ]
    for weights, xs in test_vectors:
        s_w = sum(weights)
        s_wx = sum(w * x for w, x in zip(weights, xs))
        s_wx2 = sum(w * x * x for w, x in zip(weights, xs))
        lhs = s_w * s_wx2 - s_wx * s_wx
        rhs = sum(
            weights[i] * weights[j] * (xs[i] - xs[j]) ** 2
            for i in range(len(weights))
            for j in range(i + 1, len(weights))
        )
        assert lhs == rhs >= 0
        # Weighted CS in barrier form: sum (mu_i^2 / w_i) * (sum w_i) >= (sum mu_i * s_i)^2 for s_i in {-1, +1}
        mus = [w * x for w, x in zip(weights, xs)]
        signs = [1 if (i % 2 == 0) else -1 for i in range(len(weights))]
        energy = sum(m * m / w for m, w in zip(mus, weights))
        dot = sum(m * s for m, s in zip(mus, signs))
        B = sum(weights)
        assert energy >= Fraction(dot * dot, 1) / B
        checks += 2
    return checks


def odd_cycle_and_unbiased_tail() -> int:
    checks = 0
    # Corollary 2: odd cycle k = 2m + 1, exponent identity (k-2) - k*(1 - 1/m) = 1/m
    for m in range(2, 12):
        k = 2 * m + 1
        q_exp = Fraction(m - 1, m)
        rem_exp = Fraction(k - 2, 1) - k * q_exp
        assert rem_exp == Fraction(1, m)
        cart_exp = Fraction(k - 2, k)
        assert cart_exp > q_exp
        if k == 5:
            assert q_exp == Fraction(1, 2)
            assert cart_exp == Fraction(3, 5)
            assert rem_exp == Fraction(1, 2)
        checks += 1

    # Proposition 2: unbiased tail second-moment bound for p in (0,1), C <= (1/4) N^{k-1}
    for n in range(2, 6):
        N = 1 << n
        for k in range(3, 7):
            C = Fraction(N ** (k - 1), 4)
            for p_den in (4, 10):
                p = Fraction(1, p_den)
                lb1 = (Fraction(N ** (k - 2), 1) - Fraction(2 * (1 - p) * C, N)) / p
                assert lb1 >= Fraction(N ** (k - 2), 2) / p
                checks += 1
    return checks


def hadamard_cyclic_trace_exact(n: int, sigma: int, phi, psi, A, B, alpha: int, beta: int) -> tuple[bool, Fraction]:
    """Check W_6 = sigma * I exactly over Z[1/2] without floats, and evaluate T_3(Q, Q, Q*chi_eta)."""
    N = 1 << n
    # H_{u,v} without N^{-1/2} is (-1)^{popcount(u&v)}. Multiply N^{k/2} = N^3 out of H^6.
    f1 = [((-1) ** ((alpha & x).bit_count())) * phi(x) for x in range(N)]
    f2 = [A(x) for x in range(N)]
    f3 = [f1[x] * ((-1) ** ((beta & x).bit_count())) * psi(x) for x in range(N)]
    f4 = [B(x) for x in range(N)]
    f5 = [((-1) ** ((beta & x).bit_count())) * psi(x) for x in range(N)]
    f6 = [sigma * A(x ^ alpha) * B(x ^ beta) for x in range(N)]
    oracles = [f1, f2, f3, f4, f5, f6]

    # Compute W_6 * e_0 ... W_6 * e_{N-1} scaled by N^3 (exact ints)
    for col in range(N):
        vec = [0] * N
        vec[col] = 1
        for f in reversed(oracles):
            # H * D_f * vec (unnormalized H)
            df = [f[x] * vec[x] for x in range(N)]
            vec = [sum(((-1) ** ((u & x).bit_count())) * df[x] for x in range(N)) for u in range(N)]
        for row in range(N):
            expected = sigma * (N ** 3) if row == col else 0
            assert vec[row] == expected

    # Compute |T_3(Q, Q, Q * chi_eta)|^2 where Q(x) = (-1)^binom(|x|_1, 2)
    eta = ((1 << n) - 1) if (n % 4 == 1) else 0
    Q = [(-1) ** ((x.bit_count() * (x.bit_count() - 1)) // 2) for x in range(N)]
    Qchi = [Q[x] * ((-1) ** ((eta & x).bit_count())) for x in range(N)]
    # Trace of (D_Q H D_Q H D_Qchi H) scaled by N^{3/2} = sqrt(N)^3; trace^2 * N^{-5} = |T_3|^2
    tr_int = 0
    for x in range(N):
        val = 0
        for y in range(N):
            for z in range(N):
                sgn = (-1) ** (((x & y).bit_count()) + ((y & z).bit_count()) + ((z & x).bit_count()))
                val += Q[x] * Q[y] * Qchi[z] * sgn
        tr_int += val
    t3_sq = Fraction(tr_int * tr_int, N ** 5)
    return True, t3_sq


def complementary_subspace_t6_t7() -> int:
    checks = 0
    # n = 2: L = {00, 01} (LSB bit 0), M = L^perp = {00, 10} (MSB bit 1)
    for sigma in (1, -1):
        ok, t3_sq = hadamard_cyclic_trace_exact(
            n=2,
            sigma=sigma,
            phi=lambda x: 1 if ((x >> 1) & 1) == 0 else -1,
            psi=lambda x: -1 if ((x >> 1) & 1) == 1 else 1,
            A=lambda x: 1 if (x & 1) == 0 else -1,
            B=lambda x: -1 if (x & 1) == 1 else 1,
            alpha=3,
            beta=1,
        )
        assert ok and t3_sq == Fraction(1, 4)  # |c_2| = 1/2
        checks += 1

    # n = 3: L = {000, 001, 010, 011} (bit 2 invariant), M = {000, 100} (bits 0,1 invariant)
    for sigma in (1, -1):
        ok, t3_sq = hadamard_cyclic_trace_exact(
            n=3,
            sigma=sigma,
            phi=lambda x: 1 if ((x >> 2) & 1) == 0 else -1,
            psi=lambda x: 1 if ((x >> 2) & 1) == 1 else -1,
            A=lambda x: -1 if (x & 3) == 2 else 1,
            B=lambda x: -1 if (x & 3) in (1, 3) else 1,
            alpha=5,
            beta=6,
        )
        assert ok and t3_sq == Fraction(1, 2)  # |c_3| = 1/sqrt(2)
        checks += 1
    return checks


def main() -> None:
    c_cs = poly_lagrange_cs_identity()
    c_oc = odd_cycle_and_unbiased_tail()
    c_t6 = complementary_subspace_t6_t7()
    total = c_cs + c_oc + c_t6
    payload = json.dumps({"cs": c_cs, "odd_tail": c_oc, "t6_t7": c_t6, "total": total}, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CS_CHECKS={c_cs}")
    print(f"ODD_TAIL_CHECKS={c_oc}")
    print(f"T6_T7_CHECKS={c_t6}")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
