"""Zero-float exact rational verifier for arXiv:2612.07201:
Djellout & Yang, 'Moderate Deviations and the One-Gap Phenomenon for the Hayashi-Yoshida
Estimator under Poisson Sampling'. Verifies VP algebraic identity and inspection-paradox
doubling (lambda1=lambda2=1), exact Isserlis piece-to-overhang integral equality on irregular
asynchronous grids, Schur overlap 3*g_n bound, Rayleigh long-gap kappa_pm, and n^{1/6} crossover."""

from fractions import Fraction
import hashlib
import json

TOTAL = 0
PASSED = 0
CHECK_LOG = []


def check(name: str, cond: bool, detail: str = "") -> None:
    global TOTAL, PASSED
    TOTAL += 1
    if cond:
        PASSED += 1
    CHECK_LOG.append({"name": name, "ok": bool(cond), "detail": detail})
    if not cond:
        raise AssertionError(f"FAIL: {name} ({detail})")


def main() -> None:
    # 1. Exact Poisson variance formula equivalence and balanced doubling V_P = 2 * V_evenodd
    lambdas = [(Fraction(1), Fraction(1)), (Fraction(1, 2), Fraction(3, 2)),
               (Fraction(2, 3), Fraction(4, 5)), (Fraction(3), Fraction(2))]
    sig_rho = [(Fraction(1), Fraction(1), Fraction(0)),
               (Fraction(2), Fraction(3), Fraction(1, 2)),
               (Fraction(3, 2), Fraction(5, 4), Fraction(-2, 3))]
    for l1, l2 in lambdas:
        S = l1 + l2
        Pi = l1 * l1 + l1 * l2 + l2 * l2
        coeff1_a = Fraction(2) * S / (l1 * l2)
        coeff1_b = Fraction(2) / l1 + Fraction(2) / l2
        coeff2_a = Fraction(2) * Pi / (l1 * l2 * S)
        coeff2_b = Fraction(2) / l1 + Fraction(2) / l2 - Fraction(2) / (l1 + l2)
        check("vp_coeff1_algebraic_eq", coeff1_a == coeff1_b, f"l=({l1},{l2})")
        check("vp_coeff2_algebraic_eq", coeff2_a == coeff2_b, f"l=({l1},{l2})")
        for s1, s2, rho in sig_rho:
            vp = (coeff1_a + coeff2_a * (rho ** 2)) * (s1 ** 2) * (s2 ** 2)
            # Cauchy-Schwarz positivity check
            check("vp_strict_pos", vp > 0, f"vp={vp}")
            if l1 == 1 and l2 == 1:
                v_evenodd = (Fraction(2) + Fraction(3, 2) * (rho ** 2)) * (s1 ** 2) * (s2 ** 2)
                check("balanced_poisson_doubles_evenodd", vp == 2 * v_evenodd, f"vp={vp}, ve={v_evenodd}")

    # 2. Exact Isserlis conditional variance piece sum == overhang integral h1(t), h2(t) (eq:VP-local == eq:VP-integral)
    grid_pairs = [
        ([Fraction(0), Fraction(1, 4), Fraction(3, 5), Fraction(1)],
         [Fraction(0), Fraction(1, 6), Fraction(1, 2), Fraction(4, 5), Fraction(1)]),
        ([Fraction(0), Fraction(2, 7), Fraction(5, 7), Fraction(1)],
         [Fraction(0), Fraction(1, 3), Fraction(2, 3), Fraction(1)]),
        ([Fraction(0), Fraction(1, 5), Fraction(2, 5), Fraction(4, 5), Fraction(1)],
         [Fraction(0), Fraction(1, 2), Fraction(1)]),
    ]
    for g1, g2 in grid_pairs:
        ints1 = [(g1[i], g1[i + 1]) for i in range(len(g1) - 1)]
        ints2 = [(g2[j], g2[j + 1]) for j in range(len(g2) - 1)]
        g_max = max([b - a for a, b in ints1] + [b - a for a, b in ints2])

        # Enumerate overlapping pieces K_p = I_i cap J_j with positive length
        piece_term1 = Fraction(0)
        piece_term2 = Fraction(0)
        pieces = []
        for a, b in ints1:
            overlap_len_sum = Fraction(0)
            for c, d in ints2:
                lo, hi = max(a, c), min(b, d)
                if hi > lo:
                    len_k = hi - lo
                    len_union = max(b, d) - min(a, c)
                    piece_term1 += (b - a) * (d - c)
                    piece_term2 += len_k * len_union
                    pieces.append((lo, hi, a, b, c, d))
                    overlap_len_sum += (d - c)
            # Check Schur test bound sum_{j in O(i)} |J_j| <= |I_i| + 2*g_max <= 3*g_max (lem:piece)
            check("schur_overlap_bound", overlap_len_sum <= (b - a) + 2 * g_max <= 3 * g_max,
                  f"I=({a},{b}), sumJ={overlap_len_sum}, 3g={3*g_max}")

        # Verify piecewise integral over common refinement eq:VP-integral:
        ref = sorted(set(g1) | set(g2))
        int_h1 = Fraction(0)
        int_h2 = Fraction(0)
        total_k_len = Fraction(0)
        for u, v in zip(ref[:-1], ref[1:]):
            dt = v - u
            mid = (u + v) / 2
            a, b = next((x, y) for x, y in ints1 if x <= mid <= y)
            c, d = next((x, y) for x, y in ints2 if x <= mid <= y)
            # Closest point of grid2 <= a, >= b
            pts2_left = [p for p in g2 if p <= a]
            pts2_right = [p for p in g2 if p >= b]
            el = a - max(pts2_left)
            er = min(pts2_right) - b
            h1_val = (b - a) + el + er
            h2_val = max(b, d) - min(a, c)
            int_h1 += dt * h1_val
            int_h2 += dt * h2_val
            total_k_len += dt

        check("pieces_partition_unit_interval", total_k_len == 1, f"sumK={total_k_len}")
        check("isserlis_term1_exact_integral", piece_term1 == int_h1, f"p1={piece_term1}, i1={int_h1}")
        check("isserlis_term2_exact_integral", piece_term2 == int_h2, f"p2={piece_term2}, i2={int_h2}")

    # 3. Rayleigh-Ritz long-gap 2x2 eigenvalues: (s1*s2*(rho+1))/2 and (s1*s2*(rho-1))/2 (lem:window)
    for s1, s2, rho in sig_rho:
        # Matrix M = [[0, 1/2], [1/2, 0]] * [[s1^2, s1*s2*rho], [s1*s2*rho, s2^2]]
        # Trace(M) = s1*s2*rho, Det(M) = -(1/4)*(s1^2*s2^2*(1 - rho^2))
        # Exact eigenvalues lam_+ = s1*s2*(1+rho)/2, lam_- = -s1*s2*(1-rho)/2!
        lam_plus = s1 * s2 * (1 + rho) / 2
        lam_minus = -s1 * s2 * (1 - rho) / 2
        tr_m = s1 * s2 * rho
        det_m = -Fraction(1, 4) * (s1 ** 2) * (s2 ** 2) * (1 - rho ** 2)
        check("rayleigh_2x2_vieta_trace", lam_plus + lam_minus == tr_m, "trace")
        check("rayleigh_2x2_vieta_det", lam_plus * lam_minus == det_m, "det")
        check("rayleigh_opposing_signs", lam_plus > 0 and lam_minus < 0, f"+={lam_plus}, -={lam_minus}")

    # 4. Exact MDP exponent crossover equality beta_n^2 == n^{1/4} * beta_n^{1/2} at beta_n = n^{1/6}
    # Exponent arithmetic: 2 * p == 1/4 + (1/2) * p  => (3/2) * p == 1/4 => p = 1/6, cost = n^{1/3}
    p_cross = Fraction(1, 6)
    gauss_exp = 2 * p_cross
    one_gap_exp = Fraction(1, 4) + Fraction(1, 2) * p_cross
    check("mdp_crossover_exponent_1_over_6", gauss_exp == one_gap_exp == Fraction(1, 3),
          f"g={gauss_exp}, 1gap={one_gap_exp}")

    # Crude conditional variance upper bound in Step 3(i): (3 + 2*rho^2) <= 5 (eq:expmoment)
    for _, _, rho in sig_rho:
        check("crude_var_bound_5", 3 + 2 * (rho ** 2) <= 5, f"rho={rho}")

    payload = json.dumps(CHECK_LOG, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={PASSED}/{TOTAL}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
