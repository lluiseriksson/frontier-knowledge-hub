"""Zero-float exact rational/combinatorial verifier for sharp resolutions of
open questions in Dongkyu Lim & Abdelmejid Bayad (arXiv:2612.01096),
'Centered Bernoulli-Barnes Coordinates and Sign Transitions for Higher-Dimensional Reeve Simplices'.

Pure Python stdlib (fractions.Fraction, math, hashlib, json, os). Zero floating-point arithmetic.
"""
from fractions import Fraction
import hashlib
import json
import math
import os


def harmonic(n):
    return sum((Fraction(1, j) for j in range(1, n + 1)), Fraction(0))


def harmonic2(n):
    return sum((Fraction(1, j * j) for j in range(1, n + 1)), Fraction(0))


def ceil_div(num, den):
    assert den > 0
    return (num + den - 1) // den


def exact_elem_sym_2_to_dm1(d):
    E = [1]
    for v in range(2, d):
        newE = [0] * (len(E) + 1)
        for k, val in enumerate(E):
            newE[k] += val
            newE[k + 1] += val * v
        E = newE
    return E


def exact_Qd_data(d):
    """Exact rational residue-class computation of first_neg, Q_d, leading M_d, and max|delta(a>=1)|."""
    m = d - 2
    Hd = harmonic(d)
    Hdm1 = harmonic(d - 1)
    if d % 2 == 1:
        slope = Fraction(-2, d * (d + 1) * m)

        def t_binom(r):
            if r == d:
                return Hd
            sign = 1 if (d - 1 - r) % 2 == 0 else -1
            return Fraction(sign, d * math.comb(d - 1, r))

        M_d = Fraction(d * (d + 1) * m, 2) * Hd
    else:
        slope = Fraction(2, d * (d + 1) * m) * (1 - Hdm1)
        H2d = harmonic2(d)

        def t_binom(r):
            if r == d:
                return (Hd * Hd - H2d) / 2
            sign = 1 if (d - 1 - r) % 2 == 0 else -1
            return Fraction(sign, d * math.comb(d - 1, r)) * (harmonic(r) - harmonic(d - 1 - r))

        M_d = Fraction(d * (d + 1) * m, 4) * (Hd * Hd - H2d) / (Hdm1 - 1)

    q_minus_list = []
    max_delta_a1 = Fraction(0)
    for a in range(m):
        # Verify exact endpoint identities: eps_{m-1}(a) == 0 and eps_0(a) == 1_{a>=1}
        eps_0 = ceil_div(a, m) - 0
        eps_last = ceil_div(m * a, m) - ceil_div((m - 1) * a, m)
        assert eps_0 == (1 if a >= 1 else 0)
        assert eps_last == 0

        pert = Fraction(0)
        for s in range(m):
            eps = ceil_div((s + 1) * a, m) - ceil_div(s * a, m)
            c = eps - (1 if s == 0 else 0)
            if c != 0:
                pert += c * t_binom(s + 1)
        delta = pert / (-slope)
        if a >= 1 and abs(delta) > max_delta_a1:
            max_delta_a1 = abs(delta)

        psi = t_binom(d) - a * slope + pert
        thresh = psi / (-slope)
        # Exact floor of Fraction: thresh.numerator // thresh.denominator
        q0 = max(1, (thresh.numerator // thresh.denominator) + 1)
        rem = (a - q0) % m
        q_min = q0 + rem
        assert q_min * slope + psi < 0
        if q_min - m >= 1:
            assert (q_min - m) * slope + psi >= 0
        q_minus_list.append(q_min)

    first_neg = min(q_minus_list)
    Q_d = 1 + max(max(0, qm - m) for qm in q_minus_list)
    return first_neg, Q_d, M_d, max_delta_a1


def poly_mul(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def verify_all():
    results = {}

    # ------------------------------------------------------------------
    # TEST 1: Poisson-Binomial / Darroch Mode Sandwich for N_-(d) (d = 3..100)
    #         + Zero-Collision Check b_{j-1} != b_j (d = 3..100)
    # ------------------------------------------------------------------
    darroch_checked = 0
    zeros_found = 0
    jumps = {}
    E = [1]
    for d in range(3, 101):
        v = d - 1
        newE = [0] * (len(E) + 1)
        for k, val in enumerate(E):
            newE[k] += val
            newE[k + 1] += val * v
        E = newE
        n = d - 2
        # Verify Poisson-Binomial normalization: sum_k E_k = d!/2
        assert sum(E) == math.factorial(d) // 2

        a = [E[n - k] for k in range(n + 1)]
        # Verify strict log-concavity of a_k
        for k in range(1, n):
            assert a[k] * a[k] > a[k - 1] * a[k + 1]

        k_star = a.index(max(a))
        mu = harmonic(d) - Fraction(3, 2)
        mu_floor = mu.numerator // mu.denominator
        mu_ceil = ceil_div(mu.numerator, mu.denominator)
        assert mu_floor <= k_star <= mu_ceil

        if d % 2 == 1:
            r = (d - 3) // 2
            b = [E[d - 2 - 2 * j] for j in range(r + 1)]
        else:
            r = (d - 4) // 2
            b = [E[d - 3 - 2 * j] for j in range(r + 1)]

        for j in range(1, len(b)):
            if b[j - 1] == b[j]:
                zeros_found += 1

        neg_cnt = 1 + sum(1 for j in range(1, len(b)) if b[j - 1] < b[j])
        if d % 2 == 1:
            n_lo = (k_star // 2) + 1
            n_hi = ((k_star + 1) // 2) + 1
        else:
            n_lo = ((k_star - 1) // 2) + 1 if k_star >= 1 else 1
            n_hi = (k_star // 2) + 1
        assert n_lo <= neg_cnt <= n_hi

        key = f"{'odd' if d % 2 == 1 else 'even'}_N={neg_cnt}"
        if key not in jumps:
            jumps[key] = d
        darroch_checked += 1

    assert zeros_found == 0
    assert jumps["odd_N=1"] == 3 and jumps["odd_N=2"] == 9 and jumps["odd_N=3"] == 73
    assert jumps["even_N=1"] == 4 and jumps["even_N=2"] == 26
    results["test1_darroch_negative_block_law"] = {
        "status": "PASS",
        "dimensions_verified": darroch_checked,
        "additional_zeros_d3_to_d100": zeros_found,
        "exact_jump_dimensions": jumps,
    }

    # ------------------------------------------------------------------
    # TEST 2: Exact Q_d Table Reproduction, Dimension-Uniform O(1) Residue Bound,
    #         O(d) Sandwich, Factor-of-2 Parity Crossover, & Large Oscillations
    # ------------------------------------------------------------------
    paper_table2 = {
        3: (13, 13),
        4: (37, 37),
        5: (106, 106),
        6: (149, 152),
        7: (366, 369),
        8: (402, 402),
        9: (896, 896),
        10: (849, 849),
    }
    osc_events = []
    max_delta_odd = Fraction(0)
    max_delta_even = Fraction(0)
    prev_Q = None
    parity_drops = 0

    for d in range(3, 37):
        fneg, Qd, M_d, mda = exact_Qd_data(d)
        if d in paper_table2:
            assert (fneg, Qd) == paper_table2[d], f"Table 2 mismatch at d={d}: {(fneg, Qd)}"
        # Verify dimension-uniform bounds!
        if d % 2 == 1:
            assert mda <= Fraction(6)
            if mda > max_delta_odd:
                max_delta_odd = mda
            assert M_d - 6 <= fneg <= Qd <= M_d + 2 * d
        else:
            assert mda <= Fraction(4)
            if mda > max_delta_even:
                max_delta_even = mda
            assert M_d - 4 <= fneg <= Qd <= M_d + 2 * d
            if d >= 10:
                assert Qd < prev_Q, f"Expected Q_{d} < Q_{d-1}"
                parity_drops += 1
            else:
                assert Qd > prev_Q
        if Qd > fneg:
            osc_events.append({"d": d, "first_neg": fneg, "Q_d": Qd, "osc": Qd - fneg})
        prev_Q = Qd

    # Verify analytic crossover bound M_{2k}^{even} + 4k < M_{2k-1}^{odd} - 6 for k = 15..30 (and exact Q_{2k} < Q_{2k-1} for k=5..18)
    for k in range(15, 31):
        de = 2 * k
        do = 2 * k - 1
        Hde = harmonic(de)
        H2de = harmonic2(de)
        Hdem1 = harmonic(de - 1)
        Hdo = harmonic(do)
        Me = Fraction(de * (de + 1) * (de - 2), 4) * (Hde * Hde - H2de) / (Hdem1 - 1)
        Mo = Fraction(do * (do + 1) * (do - 2), 2) * Hdo
        assert Me + 2 * de < Mo - 6

    results["test2_Qd_dimension_uniform_and_parity_split"] = {
        "status": "PASS",
        "table2_d3_to_d10_exact_match": True,
        "dimensions_verified": "3..36",
        "max_delta_odd_a_ge_1": str(max_delta_odd),
        "max_delta_even_a_ge_1": str(max_delta_even),
        "parity_crossover_Q2k_lt_Q2km1_from_d10": parity_drops,
        "oscillation_events_d3_to_d36": osc_events,
    }

    # ------------------------------------------------------------------
    # TEST 3: Exact Binomial-Coefficient Formulas [t] and [t^2] of binom(t+r, d)
    #         Verified Directly Against Expanded Falling-Factorial Polynomials
    # ------------------------------------------------------------------
    binom_checks = 0
    for d in range(3, 15):
        fact_d = math.factorial(d)
        for r in range(1, d + 1):
            # Expand prod_{j=0}^{d-1} (t + r - j)
            poly = [1]
            for j in range(d):
                poly = poly_mul(poly, [r - j, 1])
            c1 = Fraction(poly[1], fact_d)
            c2 = Fraction(poly[2], fact_d)
            if r == d:
                assert c1 == harmonic(d)
                assert c2 == (harmonic(d) ** 2 - harmonic2(d)) / 2
            else:
                sign = 1 if (d - 1 - r) % 2 == 0 else -1
                assert c1 == Fraction(sign, d * math.comb(d - 1, r))
                assert c2 == Fraction(sign, d * math.comb(d - 1, r)) * (harmonic(r) - harmonic(d - 1 - r))
            binom_checks += 1
    results["test3_exact_binom_t1_t2_identities"] = {
        "status": "PASS",
        "pairs_checked": binom_checks,
    }

    # ------------------------------------------------------------------
    # TEST 4: Generalized Symmetric Reeve Slope Family P_{d,c}(t):
    #         Exact Hockey-Stick, Parity Symmetry, & Exact c-Switch Law (c = 1, 2, 3, 4)
    # ------------------------------------------------------------------
    c_switch_checks = 0
    c_realized_exact = {1: False, 2: False, 3: False, 4: False}
    for c in [1, 2, 3, 4]:
        for d in range(2 * c + 1, 2 * c + 15):
            # Compute (d - 2c) * (d+1)! * P_{d,c}(t) via BOTH hockey-stick sum and factored form!
            # Factored form: t * prod_{j=1}^c (t^2 - j^2) * {prod_{v=c+1}^{d-c} (t+v) - prod_{v=c+1}^{d-c} (t-v)}
            p_plus = [1]
            p_minus = [1]
            for v in range(c + 1, d - c + 1):
                p_plus = poly_mul(p_plus, [v, 1])
                p_minus = poly_mul(p_minus, [-v, 1])
            diff = [p_plus[i] - p_minus[i] for i in range(len(p_plus))]
            pref = [0, 1]
            for j in range(1, c + 1):
                pref = poly_mul(pref, [-j * j, 0, 1])
            P_fact = poly_mul(pref, diff)

            # Direct hockey-stick: (d+1)! * (binom(t+d-c, d+1) - binom(t+c, d+1))
            def falling_poly(shift, deg):
                p = [1]
                for j in range(deg):
                    p = poly_mul(p, [shift - j, 1])
                return p

            h1 = falling_poly(d - c, d + 1)
            h2 = falling_poly(c, d + 1)
            P_direct = [h1[i] - h2[i] for i in range(d + 2)]
            # Pad to same length
            while len(P_fact) < len(P_direct):
                P_fact.append(0)
            assert P_fact == P_direct, f"Factorization mismatch at c={c}, d={d}"

            # Parity symmetry: P(-t) = (-1)^d P(t)
            for deg_i, coeff in enumerate(P_fact):
                if (deg_i % 2) != (d % 2):
                    assert coeff == 0

            # Sign changes among nonzero parity-allowed coefficients <= c
            nz_signs = [1 if coeff > 0 else -1 for coeff in P_fact if coeff != 0]
            changes = sum(1 for i in range(len(nz_signs) - 1) if nz_signs[i] != nz_signs[i + 1])
            assert changes <= c, f"Exceeded c sign changes at c={c}, d={d}: {changes}"
            if changes == c:
                c_realized_exact[c] = True
            c_switch_checks += 1

    assert all(c_realized_exact.values())
    results["test4_generalized_symmetric_c_switch_law"] = {
        "status": "PASS",
        "instances_verified": c_switch_checks,
        "exact_c_changes_realized": c_realized_exact,
    }

    payload = {
        "paper": "arXiv:2612.01096",
        "authors": "Dongkyu Lim & Abdelmejid Bayad",
        "title": "Centered Bernoulli-Barnes Coordinates and Sign Transitions for Higher-Dimensional Reeve Simplices",
        "verification_mode": "pure-stdlib zero-float exact Z/Q",
        "results": results,
        "overall": "ALL PASS",
    }
    encoded = json.dumps(payload, sort_keys=True, indent=2).encode("utf-8")
    sha256 = hashlib.sha256(encoded).hexdigest()
    payload["sha256"] = sha256

    cert_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "reeve_simplices_sign_transitions_sharp_cert.json")
    with open(cert_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, sort_keys=True, indent=2)

    print(json.dumps(payload, indent=2))
    print(f"\nSHA-256: {sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    verify_all()
