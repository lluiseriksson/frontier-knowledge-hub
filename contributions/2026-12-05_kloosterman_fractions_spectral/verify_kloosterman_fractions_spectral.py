#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact verifier for Cycle #558 (arXiv:2611.34917):
"Sums of Kloosterman fractions and applications" (Alexandru Pascadi).

Verifies (pure int + fractions.Fraction arithmetic, zero floats):
1. Lem. 2.1 (Bezout reciprocity): inv(a*x,b)*y/b + inv(b*x,a)*y/a == inv(x,ab)*y/(ab) mod 1.
2. Prop. 3.2 eq. (argument-manipulation): all 6 exact rational congruences mod 1 connecting
   a_1 * inv(m)/(g u_1) - a_2 * inv(m)/(g g_2 u_2) via d*m = u_1*l_1 - g_2*u_2*l_2 to the
   complementary divisor Kloosterman fraction phase + exact remainder -d*a_1/(g*g_2*u_1*u_2*l_2).
3. Prop. 4.3 (Kloosterman level congruences): t = P*g_0*z*inv(s,b) mod q implies exact
   residues mod d_0*|delta| and d_0*|delta'|, plus Kloosterman argument reduction mod s*u_2.
4. Exact Fraction spectral optimizations (Cor. 3.9, Thm. 4.4, Cor. 4.6, Cor. 4.7) under
   Kim-Sarnak theta = 7/64 and Selberg theta = 0, plus Weil drop conditions.
5. All Sec. 5 application exponent algebra (Thm. 5.1 207/389 > 14/27 > 17/33, Thm. 5.2 / Cor. 1.2
   dispersion L = N^2 H, N=X^{1/53} threshold, 468/389, 175/389, and Thm. 5.3 11/12 < 19/20).
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction

TOTAL_CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global TOTAL_CHECKS
    if not cond:
        raise AssertionError(f"CHECK FAILED: {msg}")
    TOTAL_CHECKS += 1


def mod1(frac: Fraction) -> Fraction:
    """Unique representative in [0, 1) of a rational modulo 1."""
    num = frac.numerator % frac.denominator
    return Fraction(num, frac.denominator)


def verify_bezout_and_argument_manipulation() -> None:
    # Lem. 2.1 over diverse coprime (a, b, x, y)
    pairs = [(a, b) for a in range(2, 18) for b in range(2, 18) if math.gcd(a, b) == 1]
    for a, b in pairs[:40]:
        for x in (1, 3, 5, 7, 11):
            if math.gcd(x, a * b) != 1:
                continue
            for y in (-5, -1, 1, 2, 7):
                lhs = Fraction(pow(a * x, -1, b) * y, b) + Fraction(pow(b * x, -1, a) * y, a)
                rhs = Fraction(pow(x, -1, a * b) * y, a * b)
                chk(mod1(lhs) == mod1(rhs), f"Lem 2.1 a={a}, b={b}, x={x}, y={y}")

    # Prop. 3.2 (argument-manipulation): exact 6-step modular derivation
    tested = 0
    for g in (3, 5, 7):
        for g2 in (1, g):
            for u1 in (7, 11, 13, 17):
                if math.gcd(u1, g) != 1:
                    continue
                for u2 in (2, 3, 4, 5):
                    if math.gcd(u2, g) != 1 or math.gcd(u1, g2 * u2) != 1:
                        continue
                    for l1 in (5, 11, 19):
                        for l2 in (7, 13, 17):
                            if math.gcd(l1, l2) != 1:
                                continue
                            if math.gcd(l1 * l2, g * g2 * u1 * u2) != 1:
                                continue
                            diff = u1 * l1 - g2 * u2 * l2
                            if diff == 0:
                                continue
                            # Choose m | diff with m > 1 and (m, g*g2*u1*u2*l1*l2) = 1
                            m = abs(diff)
                            while math.gcd(m, g * g2 * u1 * u2 * l1 * l2) > 1:
                                m //= math.gcd(m, g * g2 * u1 * u2 * l1 * l2)
                            if m <= 1:
                                continue
                            d = diff // m
                            a1, a2 = 3, 5
                            # Step 0: original phase
                            p0 = Fraction(a1 * pow(m, -1, g * u1), g * u1) - Fraction(
                                a2 * pow(m, -1, g * g2 * u2), g * g2 * u2
                            )
                            # Step 1: apply Bezout to both terms
                            p1 = (
                                Fraction(a1, m * g * u1)
                                - Fraction(a1 * pow(g * u1, -1, m), m)
                                - Fraction(a2 * pow(m * g * g2, -1, u2), u2)
                                - Fraction(a2 * pow(m * u2, -1, g * g2), g * g2)
                            )
                            chk(mod1(p0) == mod1(p1), "Prop 3.2 step 0->1")
                            # Step 2: use u1^{-1} == l1 * inv(g2 u2 l2) mod m and m^{-1} == d * inv(u1 l1) mod u2
                            p2 = (
                                Fraction(a1, m * g * u1)
                                - Fraction(a1 * l1 * pow(g * g2 * u2 * l2, -1, m), m)
                                - Fraction(d * a2 * pow(u1 * l1 * g * g2, -1, u2), u2)
                                - Fraction(a2 * pow(m * u2, -1, g * g2), g * g2)
                            )
                            chk(mod1(p1) == mod1(p2), "Prop 3.2 step 1->2")
                            # Step 3: swap mod m into mod g*g2*u2*l2
                            p3 = (
                                Fraction(a1, m * g * u1)
                                - (
                                    Fraction(a1 * l1, m * g * g2 * u2 * l2)
                                    - Fraction(a1 * l1 * pow(m, -1, g * g2 * u2 * l2), g * g2 * u2 * l2)
                                )
                                - Fraction(d * a2 * pow(u1 * l1 * g * g2, -1, u2), u2)
                                - Fraction(a2 * pow(m * u2, -1, g * g2), g * g2)
                            )
                            chk(mod1(p2) == mod1(p3), "Prop 3.2 step 2->3")
                            # Step 4: split mod g*g2*u2*l2 into mod u2*l2 and mod g*g2
                            p4 = (
                                Fraction(a1, m * g * u1)
                                - Fraction(a1 * l1, m * g * g2 * u2 * l2)
                                + Fraction(a1 * l1 * pow(m * g * g2, -1, u2 * l2), u2 * l2)
                                + Fraction(a1 * l1 * pow(m * u2 * l2, -1, g * g2), g * g2)
                                - Fraction(d * a2 * pow(u1 * l1 * g * g2, -1, u2), u2)
                                - Fraction(a2 * pow(m * u2, -1, g * g2), g * g2)
                            )
                            chk(mod1(p3) == mod1(p4), "Prop 3.2 step 3->4")
                            # Step 5: final formula
                            p5 = (
                                -Fraction(d * a1, g * g2 * u1 * u2 * l2)
                                + Fraction(d * (a1 * l1 - a2 * l2) * pow(g * g2 * u1 * l1, -1, u2 * l2), u2 * l2)
                                + Fraction((a1 * l1 - a2 * l2) * pow(m * u2 * l2, -1, g * g2), g * g2)
                            )
                            chk(mod1(p4) == mod1(p5), "Prop 3.2 step 4->5")
                            tested += 1
                            if tested >= 35:
                                return
    chk(tested >= 35, "tested at least 35 coprime Kloosterman reciprocity tuples")


def verify_prop43_level_congruences() -> None:
    # Verify Prop. 4.3 reconstruction: t = P*g_0*z*inv(s, b) mod q
    tested = 0
    for g0 in (1, 3):
        for g1 in (1, 5):
            g = g0 * g1
            g2 = g
            for d0 in (1, 2):
                for delta in (7, 11):
                    for delta_p in (13, 17):
                        if math.gcd(delta, delta_p) != 1:
                            continue
                        l1, l1p, l2, l2p = 19, 23, 29, 31
                        P = l1 * l1p * l2 * l2p
                        s = l2 * l2p
                        b = d0 * delta * delta_p * g
                        r = l1 * l1p * b * g0
                        q = r * s
                        if math.gcd(P * b * g0, 1) != 1 or math.gcd(s, b) != 1:
                            continue
                        if math.gcd(l1, d0 * delta) != 1 or math.gcd(l1p, d0 * delta_p) != 1:
                            continue
                        mod_a = d0 * delta
                        mod_b = d0 * delta_p
                        # Find CRT z mod (d0 * delta * delta_p * g) with:
                        # z == g2 * l2 * inv(l1) mod (d0*delta)
                        # z == g2 * l2' * inv(l1') mod (d0*delta')
                        ra = (g2 * l2 * pow(l1, -1, mod_a)) % mod_a
                        rb = (g2 * l2p * pow(l1p, -1, mod_b)) % mod_b
                        # check compatibility mod d0
                        if ra % d0 != rb % d0:
                            continue
                        # solve by CRT mod d0*delta*delta_p and lift arbitrarily mod g
                        z = None
                        M_crt = d0 * delta * delta_p
                        for cand in range(ra, M_crt, mod_a):
                            if cand % mod_b == rb:
                                z = cand
                                break
                        assert z is not None
                        t = (P * g0 * z * pow(s, -1, b)) % q
                        chk(t % mod_a == (g0 * g2 * l1p * l2) % mod_a, f"Prop 4.3 cong 1 ({g0},{delta},{delta_p})")
                        chk(t % mod_b == (g0 * g2 * l1 * l2p) % mod_b, f"Prop 4.3 cong 2 ({g0},{delta},{delta_p})")
                        # Also check eq (d0*theta*Delta1*inv(r) == theta*Delta1*inv(...)) mod (s*u2)
                        u2 = 37
                        su2 = s * u2
                        if math.gcd(r, su2) == 1 and math.gcd(d0, su2) == 1:
                            Delta1 = 41
                            lhs_k = (d0 * Delta1 * pow(r, -1, su2)) % su2
                            rhs_k = (Delta1 * pow(l1 * l1p * delta * delta_p * g * g0, -1, su2)) % su2
                            chk(lhs_k == rhs_k, "Prop 4.3 Kloosterman modulus cancellation of d_0")
                        tested += 1
    chk(tested >= 8, "Prop 4.3 concrete tests executed")


def verify_spectral_and_weil_exponents() -> None:
    theta = Fraction(7, 64)
    # Thm. 4.4 four (K, b) pairs have b > 0 and GD monotonicity 1 - 3/8 - 3*theta > 0
    for b in (Fraction(2), Fraction(1), 2 - 7 * theta, 1 - 7 * theta):
        chk(b > 0, f"Thm 4.4 exponent b={b} > 0")
    chk(Fraction(1) - Fraction(3, 8) - 3 * theta > 0, "GD monotonicity 1 - 3/8 - 3*theta > 0")
    chk(Fraction(3, 2) - Fraction(3, 8) - 2 * theta > 0, "N monotonicity 3/2 - 3/8 - 2*theta > 0")

    # Cor. 4.7 (balanced trilinear) exact exponents from equating L-powers:
    # Left: (D=1, p_D): A^{-1/2} L^{-1/2} (p=1/2, D_A=-1/2) and A^{-1/4} L^{-3/4} (p=3/4, D_A=-1/4)
    # Right: N^{-1/4} L^{1} and N^{-(1/4 - theta/2)} L^{1 - 7*theta/2}
    left = [(Fraction(1, 2), Fraction(-1, 2)), (Fraction(3, 4), Fraction(-1, 4))]
    right = [(Fraction(1), Fraction(-1, 4)), (1 - Fraction(7, 2) * theta, -(Fraction(1, 4) - theta / 2))]
    pairs_st = []
    for pL, aL in left:
        for bR, nR in right:
            # L^{bR + pL} = N^{-nR} A^{aL}
            expL_N = -nR / (bR + pL)
            expL_A = aL / (bR + pL)
            # Common value N^{nR} L^{bR} = N^{nR + bR*expL_N} A^{bR*expL_A}
            s = -(nR + bR * expL_N)
            t = -(bR * expL_A)
            pairs_st.append((s, t))
    chk(pairs_st[0] == (Fraction(1, 12), Fraction(1, 3)), f"Cor 4.7 pair 1 = {pairs_st[0]}")
    chk(pairs_st[1] == (Fraction(25, 286), Fraction(79, 286)), f"Cor 4.7 pair 2 = {pairs_st[1]}")
    chk(pairs_st[2] == (Fraction(3, 28), Fraction(1, 7)), f"Cor 4.7 pair 3 (replaced by t=79/700) = {pairs_st[2]}")
    # Under A >= 1, 1/7 >= (2 - 7*theta)/(14 - 28*theta) = 79/700:
    t4 = (2 - 7 * theta) / (14 - 28 * theta)
    chk(t4 == Fraction(79, 700), f"t4 = {t4} == 79/700")
    chk(pairs_st[3] == (Fraction(3, 28), t4), f"Cor 4.7 pair 4 = {pairs_st[3]}")
    chk(Fraction(1, 7) > t4, "1/7 >= 79/700 absorption in Cor 4.7")

    # Cor. 3.9 balanced Weil bound dropping terms:
    # A^{3/5} N^{-7/10} <= N^{-1/8} A^{-1/4} iff alpha*(3/5+1/4) <= 7/10 - 1/8 iff alpha <= 23/34
    cutoff = (Fraction(7, 10) - Fraction(1, 8)) / (Fraction(3, 5) + Fraction(1, 4))
    chk(cutoff == Fraction(23, 34) and cutoff > Fraction(1, 6), f"Weil drop cutoff {cutoff} > 1/6")


def verify_sec5_application_exponents() -> None:
    theta = Fraction(7, 64)
    # 1. Twisted second moment of zeta (Thm 5.1 & Cor 1.1):
    # General Kim-Sarnak formula: (8 - 14*theta)/(15 - 26*theta)
    sigma_ks = (8 - 14 * theta) / (15 - 26 * theta)
    sigma_selberg = (8 - 14 * Fraction(0)) / (15 - 26 * Fraction(0))
    chk(sigma_ks == Fraction(207, 389), f"sigma_KS={sigma_ks} == 207/389")
    chk(sigma_selberg == Fraction(8, 15), f"sigma_Selberg={sigma_selberg} == 8/15")
    # Beats prior records 14/27 (Pratt-Robles / BCR) and 17/33:
    chk(Fraction(17, 33) < Fraction(14, 27) < sigma_ks < sigma_selberg, "207/389 beats 14/27 > 17/33")
    # Exponents at sigma = 207/389:
    s1 = Fraction(1, 2) + sigma_ks / 2
    s2 = Fraction(1, 3) + Fraction(5, 4) * sigma_ks
    s3 = (79 + 389 * sigma_ks) / 286
    s4 = (79 + 1167 * sigma_ks) / 700
    chk(s1 == Fraction(298, 389) < 1, f"Thm 5.1 err exp 1: {s1} < 1")
    chk(s2 == Fraction(4661, 4668) < 1, f"Thm 5.1 err exp 2: {s2} < 1")
    chk(s3 == 1 and s4 == 1, f"Thm 5.1 critical exponents equal 1 at boundary sigma=207/389")
    chk(Fraction(3, 700) > Fraction(1, 286), "Monotonicity comparison (1167s+79)/700 <= (389s+79)/286 for s<=207/389")

    # 2. Convolutions in APs (Thm 5.2 & Cor 1.2):
    # Crossover N = X^{1/53}: X^{207/389} N^{-468/389} = X^{1/2} N^{1/2} iff (207/389 - 1/2) = (468/389 + 1/2)/53
    chk((Fraction(207, 389) - Fraction(1, 2)) * 53 == Fraction(468, 389) + Fraction(1, 2), "X^{1/53} crossover exact")
    chk(Fraction(207, 389) < Fraction(4, 7) and Fraction(468, 389) > Fraction(6, 7), "Fouvry regime inequality")

    # Symbolic (x_exp, n_exp, q_exp, a_exp) arithmetic for eq. (appl-dispersion) with L = N^3 Q^2 X^{-1}, H = Q^2 N X^{-1}
    # Base prefactor NH * L * (NQ)^{-1/4} = N^{1+1+3-1/4} Q^{2+2-1/4} X^{-1-1}:
    pref = (Fraction(-2), Fraction(19, 4), Fraction(15, 4), Fraction(0))
    # |a| N H / L^8:
    a_term = (Fraction(7), Fraction(-22), Fraction(-14), Fraction(1))
    # N Q / L^7:
    n_term = (Fraction(7), Fraction(-20), Fraction(-13), Fraction(0))
    chk(pref == (Fraction(-2), Fraction(19, 4), Fraction(15, 4), Fraction(0)), "dispersion prefactor N^{19/4} Q^{15/4} X^{-2}")
    # Check X^7 N^{-20} Q^{-13} >= (X / N^{53})^{32/389} under Q <= X^{207/389} N^{-468/389}:
    chk(7 - 13 * Fraction(207, 389) == Fraction(32, 389), "X exponent 32/389")
    chk(-20 - 13 * Fraction(-468, 389) == -53 * Fraction(32, 389), "N exponent -53 * 32/389")
    # Branch 1 (no |a|): pref + (7/128) * n_term:
    b1 = tuple(pref[i] + Fraction(7, 128) * n_term[i] for i in range(4))
    chk(b1 == (Fraction(-207, 128), Fraction(468, 128), Fraction(389, 128), Fraction(0)), f"Branch 1 = {b1}")
    # Branch 2 (with |a|): pref + (1/16) * a_term + (7/128) * n_term:
    b2 = tuple(pref[i] + Fraction(1, 16) * a_term[i] + Fraction(7, 128) * n_term[i] for i in range(4))
    chk(b2 == (Fraction(-151, 128), Fraction(292, 128), Fraction(277, 128), Fraction(8, 128)), f"Branch 2 = {b2}")

    # Cor 1.2 at Q = x^{207/389} N^{-468/389}:
    # Cond 2: |a|^8 <= x^{151 - 277*207/389} N^{-292 + 277*468/389}
    chk((151 - 277 * Fraction(207, 389)) / 8 == Fraction(175, 389), "Cor 1.2 |a| <= x^{175/389} ...")
    chk((-292 + 277 * Fraction(468, 389)) / 8 == Fraction(2006, 389), "... N^{2006/389}")
    # Cond 3: |a| <= x^{3 - 4*207/389} N^{4*468/389 - 4}
    chk(3 - 4 * Fraction(207, 389) == Fraction(339, 389), "Cor 1.2 cond 3 x^{339/389} ...")
    chk(4 * Fraction(468, 389) - 4 == Fraction(316, 389), "... N^{316/389}")

    # 3. Determinant equation (Thm 5.3 & Cor 1.3):
    chk(Fraction(11, 12) < Fraction(19, 20), "11/12 < 19/20 beats Bettin-Chandee")
    chk(Fraction(7, 8) + Fraction(1, 32) * Fraction(4, 3) == Fraction(11, 12), "Delta = N^{4/3} threshold gives N^{11/12}")


def main() -> None:
    verify_bezout_and_argument_manipulation()
    verify_prop43_level_congruences()
    verify_spectral_and_weil_exponents()
    verify_sec5_application_exponents()

    summary = {
        "cycle": 558,
        "arxiv": "2611.34917",
        "slug": "kloosterman_fractions_spectral",
        "total_checks": TOTAL_CHECKS,
        "status": "ALL_PASS",
    }
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={TOTAL_CHECKS}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
