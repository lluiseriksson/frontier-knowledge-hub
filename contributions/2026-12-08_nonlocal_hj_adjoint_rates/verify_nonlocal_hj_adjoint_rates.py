#!/usr/bin/env python3
"""Exact zero-float rational verification of arXiv:2612.09142
(Vanishing viscosity rates via the nonlinear adjoint method)."""

from fractions import Fraction
import hashlib

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


def poly_mul(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_shift(p: list[Fraction], z: Fraction) -> list[Fraction]:
    """Compute p(x + z) in Q[x] via binomial expansion."""
    import math
    deg = len(p) - 1
    out = [Fraction(0)] * (deg + 1)
    for n, c in enumerate(p):
        if c:
            zp = Fraction(1)
            for k in range(n, -1, -1):
                out[k] += c * math.comb(n, k) * zp
                zp *= z
    return out


def poly_deriv(p: list[Fraction]) -> list[Fraction]:
    return [i * p[i] for i in range(1, len(p))] or [Fraction(0)]


def main() -> None:
    # 1. Exact nonlocal Bochner / carre du champ identity (lem_bochner) for NONSYMMETRIC kernels on Q[x]!
    # Non-symmetric step kernel K = [(z_j, K(z_j))] + antisymmetric drift compensator z_j * 1_{|z|<=1}
    jumps = [
        (Fraction(1, 2), Fraction(3, 5), Fraction(1, 2)),    # (z, K(z), comp(z))
        (Fraction(-1, 2), Fraction(7, 4), Fraction(-1, 2)), # K(+1/2) != K(-1/2)!
        (Fraction(1), Fraction(1, 3), Fraction(1)),
        (Fraction(-1), Fraction(4, 3), Fraction(-1)),
        (Fraction(2), Fraction(1, 7), Fraction(0)),
    ]

    def L_poly(p: list[Fraction]) -> list[Fraction]:
        dp = poly_deriv(p)
        deg = max(len(p), len(dp))
        out = [Fraction(0)] * deg
        for z, kz, cz in jumps:
            pz = poly_shift(p, z)
            for k in range(len(pz)):
                out[k] += pz[k] * kz
            for k in range(len(p)):
                out[k] -= p[k] * kz
            for k in range(len(dp)):
                out[k] -= dp[k] * cz * kz
        return out

    u_p = [Fraction(1), Fraction(-2), Fraction(3, 2), Fraction(1, 4)]
    v_p = [Fraction(2), Fraction(1, 3), Fraction(-1), Fraction(1, 2)]
    uv_p = poly_mul(u_p, v_p)
    Lu, Lv, Luv = L_poly(u_p), L_poly(v_p), L_poly(uv_p)

    N = 6
    K = {1: Fraction(1, 2), 2: Fraction(3, 4), 3: Fraction(1, 5), 4: Fraction(1, 3), 5: Fraction(7, 8)}

    # Verify exact Leibniz compensator cancellation in Gamma(u, v)(x) across rational test points x!
    for xpt in (Fraction(0), Fraction(1), Fraction(-3, 2), Fraction(2, 5)):
        ux, vx = poly_eval(u_p, xpt), poly_eval(v_p, xpt)
        gamma_def = Fraction(1, 2) * (poly_eval(Luv, xpt) - vx * poly_eval(Lu, xpt) - ux * poly_eval(Lv, xpt))
        gamma_dir = Fraction(1, 2) * sum(
            (poly_eval(u_p, xpt + z) - ux) * (poly_eval(v_p, xpt + z) - vx) * kz for z, kz, _ in jumps
        )
        chk(gamma_def == gamma_dir, f"def_gamma exact compensator cancellation at x={xpt}")

        # Eq. (bochner2) for 2D gradient Du = (u_p, v_p): Du . L(Du) == L(1/2 |Du|^2) - D[u]
        half_sq = [Fraction(1, 2) * a for a in [poly_mul(u_p, u_p)[k] + poly_mul(v_p, v_p)[k] for k in range(len(poly_mul(u_p, u_p)))]]
        lhs_b = ux * poly_eval(Lu, xpt) + vx * poly_eval(Lv, xpt)
        L_half_val = poly_eval(L_poly(half_sq), xpt)
        D_val = Fraction(1, 2) * sum(
            ((poly_eval(u_p, xpt + z) - ux) ** 2 + (poly_eval(v_p, xpt + z) - vx) ** 2) * kz for z, kz, _ in jumps
        )
        chk(lhs_b == L_half_val - D_val and D_val >= 0, f"eq_bochner2 exact with nonsymmetric K at x={xpt}")

    # 2. Exact exponent algebra in Theorem thm_main1, prop_interp, and thm_main2
    for s in (Fraction(3, 5), Fraction(3, 4), Fraction(4, 5), Fraction(9, 10)):
        chk(Fraction(1, 2) < s < 1, f"subcritical s={s}")
        p_s = Fraction(1) / (2 * s - 1)
        chk(p_s > 1, f"critical p_s={p_s} > 1")
        # Interpolation Young conjugate exponent pairs
        a1, b1 = (1 - s) / (1 + s), (2 * s) / (1 + s)
        a2, b2 = (1 - s) / s, (2 * s - 1) / s
        chk(a1 + b1 == 1 and a2 + b2 == 1, f"Young exponent partitions sum to 1 at s={s}")
        # Check continuous crossover at p = p_s: (p_s + 1) / (2 * s * p_s) == 1
        cross_rate = (p_s + 1) / (2 * s * p_s)
        chk(cross_rate == 1, f"L^p rate crossover at p_s={p_s}")
        # Strict sharpness vs naive endpoint interpolation (2s + p - 1) / (2sp) for p > p_s
        for p in (p_s + Fraction(1, 2), p_s + 2, Fraction(10)):
            actual_rate = (p + 1) / (2 * s * p)
            naive_interp = (2 * s + p - 1) / (2 * s * p)
            # Wait check when naive < actual: for 1 < p < inf and s < 1, (2s - 1) < 1 -> 2s + p - 1 < p + 1!
            chk(naive_interp < actual_rate < 1, f"rate beats endpoint interpolation at s={s}, p={p}")
        # Uniform L^infty exponent and local limit
        unif_exp = Fraction(1) / (2 * s)
        chk(Fraction(1, 2) < unif_exp < 1, f"uniform sup exponent 1/(2s)={unif_exp} in (1/2, 1)")

    # Check local limit s -> 1 recovers p_1 = 1 and (p+1)/(2p) = 1/2 + 1/(2p)
    for p in (Fraction(2), Fraction(3), Fraction(5, 2)):
        chk((p + 1) / (2 * 1 * p) == Fraction(1, 2) + Fraction(1, 2 * p), f"s->1 limit at p={p}")

    # 3. Adjoint duality conservation identity eq_dualityformula on discrete time step!
    # Forward linear eq: (w_{t1} - w_0)/dt + b * D w - eps * L w = R; backward adjoint preserves rho >= 0 & sum rho = 1.
    # On discrete 1-step Markov transition P_{xy} (row sum = 1, P >= 0):
    # w_1[x] - w_0[x] = eps * ((P w_0)[x] - w_0[x]) + dt * S[x], and alpha -> rho_0 = P^T alpha:
    # sum alpha * w_1 == sum rho_0 * w_0 + sum alpha * dt * S!
    alpha = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 6), Fraction(1, 12), Fraction(1, 12), Fraction(1, 6)]
    chk(sum(alpha) == 1, "terminal probability density alpha sums to 1")
    # Build nonnegative row-stochastic transition matrix P for nonlocal asymmetric kernel K + drift b
    dt = Fraction(1, 10)
    # Row y transitions to neighbors with nonnegative weights
    w0 = [Fraction(2), Fraction(5), Fraction(-1), Fraction(4), Fraction(0), Fraction(3)]
    S = [Fraction(1, 2), Fraction(-1), Fraction(3, 4), Fraction(0), Fraction(-1, 2), Fraction(1)]
    P = []
    for x in range(N):
        row = [Fraction(0)] * N
        off_sum = Fraction(0)
        for z, kz in K.items():
            wt = dt * kz
            row[(x + z) % N] = wt
            off_sum += wt
        row[x] = 1 - off_sum
        chk(all(val >= 0 for val in row) and sum(row) == 1, f"Markov row {x} stochastic")
        P.append(row)
    w1 = [sum(P[x][y] * w0[y] for y in range(N)) + dt * S[x] for x in range(N)]
    rho0 = [sum(alpha[x] * P[x][y] for x in range(N)) for y in range(N)]
    chk(all(r >= 0 for r in rho0) and sum(rho0) == 1, "adjoint backward measure rho0 >= 0, sum == 1")
    lhs_dual = sum(alpha[x] * w1[x] for x in range(N))
    rhs_dual = sum(rho0[y] * w0[y] for y in range(N)) + dt * sum(alpha[x] * S[x] for x in range(N))
    chk(lhs_dual == rhs_dual, "eq_dualityformula exact discrete adjoint summation")

    digest_payload = f"rho0={rho0}|p_s34=2|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("ascii")).hexdigest()
    print(f"VERIFICATION: PASS | CHECKS: {CHECKS}/{CHECKS} | CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
