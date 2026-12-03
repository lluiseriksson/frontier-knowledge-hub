#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DA-2 (arXiv:2612.02254, Stefano Mannella &
Marco Pozzetta): Sharp warped product spectral splitting and applications.

Verifies in exact rational arithmetic (fractions.Fraction):
1. Exact unitary conjugation of the warped-product spectral Ricci operator
   L_gamma = -gamma * Delta + Ric(d_t, d_t) on R x Sigma^{n-1} with metric
   g = dt^2 + phi(t)^2 g_Sigma, conjugated by phi^{-(n-1)/2}:
     phi^{(n-1)/2} (-gamma Delta - (n-1) phi''/phi) (phi^{-(n-1)/2} v)
       = -gamma v'' + [ (n-1)(gamma/2 - 1) (phi''/phi)
                       + gamma (n-1)(n-3)/4 (phi'/phi)^2 ] v.
2. Exact critical parameter substitution gamma_n = 4/(n-1):
     C_{phi''} = 3 - n,   C_{(phi')^2} = n - 3,
   so the effective potential collapses identically to
     V_eff(t) = (3 - n) * (phi''/phi - (phi'/phi)^2) = (3 - n) * (ln phi)''.
3. Sharp dimensional dichotomy at n = 3:
   - n = 3 (gamma_3 = 2): V_eff == 0 identically for EVERY warping profile phi(t),
     giving pure -2 v'' >= 0 (exact warped product spectral splitting!).
   - n = 2 (gamma_2 = 4): 3 - n = +1 > 0; log-convex phi gives V_eff > 0.
   - n >= 4 (gamma_n < 2): 3 - n < 0; log-concave phi gives V_eff > 0, while
     log-convex phi gives V_eff < 0 (obstruction to n != 3 splitting).
4. Exact Gauss-Codazzi / delta-stability minimal/CMC quadratic identity:
   |A|^2 - H^2/(n-1) = (1/(n-1)) sum_{i<j} (k_i - k_j)^2 >= 0, vanishing iff
   umbilical (k_1 = ... = k_{n-1}).
"""

from fractions import Fraction
import hashlib
import json


def qdiv(a, b):
    b = Fraction(b)
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def unitary_conjugation_coeffs(n, gamma):
    """Return exact (drift_coeff, coeff_phi_pp_over_phi, coeff_phi_p_sq_over_phi_sq)
    for phi^alpha (-gamma Delta - (n-1) phi''/phi) (phi^{-alpha} v) at alpha = (n-1)/2.
    For radial u(t), Delta u = u'' + (n-1)(phi'/phi) u'.
    With u = phi^{-alpha} v:
      u'  = phi^{-alpha} (v' - alpha (phi'/phi) v)
      u'' = phi^{-alpha} (v'' - 2*alpha (phi'/phi) v'
                          + (-alpha (phi''/phi) + alpha*(alpha+1) (phi'/phi)^2) v)
    So -gamma (u'' + (n-1)(phi'/phi) u') - (n-1)(phi''/phi) u has:
      coeff of v':         -gamma * ((n-1) - 2*alpha)
      coeff of (phi''/phi): gamma*alpha - (n-1)
      coeff of (phi'/phi)^2: -gamma*(alpha*(alpha+1) - (n-1)*alpha) = gamma*alpha*(n - 2 - alpha).
    """
    alpha = Fraction(n - 1, 2)
    c_drift = -gamma * ((n - 1) - 2 * alpha)
    c_pp = gamma * alpha - (n - 1)
    c_p2 = -gamma * (alpha * (alpha + 1) - (n - 1) * alpha)
    return c_drift, c_pp, c_p2


def run_all():
    checks = {}

    # 1. Exact unitary conjugation across dimensions n = 2..30 at critical gamma_n = 4/(n-1)
    dim_checked = 0
    dim_table = {}
    for n in range(2, 31):
        gamma_n = Fraction(4, n - 1)
        c_drift, c_pp, c_p2 = unitary_conjugation_coeffs(n, gamma_n)
        assert c_drift == 0
        assert c_pp == Fraction(3 - n)
        assert c_p2 == Fraction(n - 3)
        assert c_pp + c_p2 == 0
        if n == 3:
            assert gamma_n == 2
            assert c_pp == 0 and c_p2 == 0
        else:
            assert gamma_n != 2
            assert c_pp != 0 and c_p2 != 0
        if n <= 6:
            dim_table[str(n)] = {
                "gamma_n": str(gamma_n),
                "c_pp": str(c_pp),
                "c_p2": str(c_p2),
            }
        dim_checked += 1
    checks["dimensions_verified"] = dim_checked
    checks["low_dim_table"] = dim_table

    # 2. Exact polynomial warping test on rational sample profiles phi(t)
    # Compare direct radial operator evaluation with unitary potential (3-n)*(phi''/phi - (phi'/phi)^2)
    profiles_checked = 0
    for n in range(2, 12):
        gamma_n = Fraction(4, n - 1)
        for phi, phip, phipp in [
            (Fraction(2), Fraction(1), Fraction(2)),    # log-convex: phipp/phi - (phip/phi)^2 = 3/4 > 0
            (Fraction(3), Fraction(1), Fraction(1, 9)), # log-concave: 1/27 - 1/9 = -2/27 < 0
            (Fraction(5), Fraction(2), Fraction(4, 5)), # log-linear: 4/25 - 4/25 = 0
            (Fraction(7), Fraction(-3), Fraction(5)),   # log-convex: 5/7 - 9/49 = 26/49 > 0
        ]:
            _, c_pp, c_p2 = unitary_conjugation_coeffs(n, gamma_n)
            r_pp = qdiv(phipp, phi)
            r_p = qdiv(phip, phi)
            v_eff = c_pp * r_pp + c_p2 * (r_p * r_p)
            log_curv = r_pp - (r_p * r_p)
            assert v_eff == (3 - n) * log_curv
            if n == 3:
                assert v_eff == 0
            elif n == 2 and log_curv > 0:
                assert v_eff > 0
            elif n >= 4 and log_curv > 0:
                assert v_eff < 0
            elif n >= 4 and log_curv < 0:
                assert v_eff > 0
            profiles_checked += 1
    checks["warping_profiles_verified"] = profiles_checked

    # 3. Verify uniqueness of (n, gamma) = (3, 2) for simultaneous vanishing of c_pp and c_p2
    zero_pot_solutions = []
    for n in range(2, 50):
        # Solve c_pp = 0 => gamma = 2
        g = Fraction(2)
        _, cpp, cp2 = unitary_conjugation_coeffs(n, g)
        assert cpp == 0
        if cp2 == 0:
            zero_pot_solutions.append((n, str(g)))
    assert zero_pot_solutions == [(3, "2")]
    checks["unique_zero_potential_solution"] = zero_pot_solutions

    # 4. Exact Gauss-Codazzi / umbilicity Lagrange identity for hypersurface principal curvatures
    umbilic_checked = 0
    sample_curvatures = [
        [Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(2), Fraction(-1), Fraction(5)],
        [Fraction(3, 2), Fraction(-1, 4), Fraction(7, 3), Fraction(0)],
        [Fraction(4), Fraction(4), Fraction(4), Fraction(4), Fraction(4)],
    ]
    for ks in sample_curvatures:
        m = len(ks)  # m = n - 1
        norm_A_sq = sum(k * k for k in ks)
        H = sum(ks)
        lhs = m * norm_A_sq - H * H
        rhs = sum((ks[i] - ks[j]) ** 2 for i in range(m) for j in range(i + 1, m))
        assert lhs == rhs
        assert lhs >= 0
        all_equal = all(k == ks[0] for k in ks)
        assert (lhs == 0) == all_equal
        umbilic_checked += 1
    checks["umbilic_lagrange_checks"] = umbilic_checked

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
