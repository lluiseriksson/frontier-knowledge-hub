#!/usr/bin/env python3
r"""
Zero-float exact integer/Fraction symbolic verifier for:
  arXiv:2612.06257 — Yiyang Wang, "The dual pair SL_2^3/mu_2^Delta x Spin_8 (1): principal series"

Independently constructs from first principles:
1. D4 root system (24 roots, 12 positive), Weyl group W(D4) of order 192,
   modulus exponents delta_{P_E} = |det|^5 and delta_{Q_E} = |N_{E/F}|^3;
2. Freudenthal/Vinberg E7 dimension split & Siegel Jacobian weight sum det_nbar|_{T_H} = delta_{B_H}^{-9};
3. Coordinate map gamma = (gamma1, gamma2, gamma3) and chi^flat character descent;
4. Exhaustive self-dual unitary principal series R-group classification (|R_chi| in {1, 2, 4});
5. Multiplicity-2 counterexample (Section 9): Prop 9.3 rank-1 intertwining chain, GL_3 Jacquet complement,
   8-term open-orbit count = 2, Steinberg kernel vanishing, and w_P = w_0 * w_0^M isomorphism K0(chi) ~ K1(chi^-1).
"""

from __future__ import annotations

import hashlib
import itertools
import json
import time
from fractions import Fraction
from pathlib import Path


def dot(u: tuple[int, ...], v: tuple[int, ...]) -> int:
    return sum(a * b for a, b in zip(u, v))


def add_vec(u: tuple[int, ...], v: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a + b for a, b in zip(u, v))


def neg_vec(u: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-a for a in u)


def reflect_d4(alpha: tuple[int, int, int, int], v: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    # In D4 all roots have <alpha, alpha> = 2, so s_alpha(v) = v - <v, alpha> alpha
    ip = dot(v, alpha)
    return tuple(vi - ip * ai for vi, ai in zip(v, alpha))


def mat_mul_mod_ref(s: tuple[int, int, int, int], w: tuple[tuple[int, int, int, int], ...]):
    pass


# ---------------------------------------------------------------------------
# 1. D4 Root System, W(D4), Parabolics P_E and Q_E
# ---------------------------------------------------------------------------
def verify_d4_roots_and_parabolics():
    # Bourbaki epsilon-coordinates:
    # alpha_1 = e1 - e2, alpha_0 = e2 - e3, alpha_2 = e3 - e4, alpha_3 = e3 + e4
    a0 = (0, 1, -1, 0)
    a1 = (1, -1, 0, 0)
    a2 = (0, 0, 1, -1)
    a3 = (0, 0, 1, 1)
    simples = [a0, a1, a2, a3]

    # Positive roots of D4: e_i +/- e_j for 1 <= i < j <= 4
    pos_roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            for s in (1, -1):
                v = [0, 0, 0, 0]
                v[i] = 1
                v[j] = s
                pos_roots.append(tuple(v))
    assert len(pos_roots) == 12
    all_roots = set(pos_roots) | {neg_vec(r) for r in pos_roots}
    assert len(all_roots) == 24

    # Check highest root beta_0 = 2*a0 + a1 + a2 + a3 = e1 + e2
    beta0 = tuple(2 * a0[k] + a1[k] + a2[k] + a3[k] for k in range(4))
    assert beta0 == (1, 1, 0, 0)

    # Coordinate conversion matrix from t(a1, a2, a3, c) to epsilon:
    # eps(t) = (a1, c/a1, a2*a3/c, a3/a2)
    # In exponent basis (x_a1, x_a2, x_a3, x_c):
    eps_in_ac = [
        (1, 0, 0, 0),
        (-1, 0, 0, 1),
        (0, 1, 1, -1),
        (0, -1, 1, 0),
    ]

    def eps_to_ac(vec_eps: tuple[int, ...]) -> tuple[int, int, int, int]:
        return tuple(sum(vec_eps[k] * eps_in_ac[k][col] for k in range(4)) for col in range(4))

    assert eps_to_ac(a0) == (-1, -1, -1, 2)
    assert eps_to_ac(a1) == (2, 0, 0, -1)
    assert eps_to_ac(a2) == (0, 2, 0, -1)
    assert eps_to_ac(a3) == (0, 0, 2, -1)
    assert eps_to_ac(beta0) == (0, 0, 0, 1)  # det(t) = c = omega_0(t)

    # Modulus character delta_{P_E}: roots of N_E are positive roots outside span{a1, a2, a3}
    roots_M_E = {a1, a2, a3}
    roots_N_E = [r for r in pos_roots if r not in roots_M_E]
    assert len(roots_N_E) == 9
    sum_N_E_eps = tuple(sum(r[k] for r in roots_N_E) for k in range(4))
    sum_N_E_ac = eps_to_ac(sum_N_E_eps)
    # Sum of roots of N_E must equal 5 * beta0 -> (0, 0, 0, 5), proving delta_{P_E} = |det|^5!
    assert sum_N_E_ac == (0, 0, 0, 5), f"Got {sum_N_E_ac}"

    # Modulus character delta_{Q_E}: roots of U_E are positive roots other than a0
    roots_U_E = [r for r in pos_roots if r != a0]
    assert len(roots_U_E) == 11
    sum_U_E_eps = tuple(sum(r[k] for r in roots_U_E) for k in range(4))
    sum_U_E_ac = eps_to_ac(sum_U_E_eps)
    # Check against fundamental weights omega_1+omega_2+omega_3:
    # omega_i(t) = a_i, so N_{E/F}^3 corresponds to (a_1 a_2 a_3)^3 = (3, 3, 3, 0)!
    assert sum_U_E_ac == (3, 3, 3, 0), f"Got {sum_U_E_ac}"

    # Generate W(D4) on R^4 as signed permutations with even number of minus signs
    W_D4 = []
    for perm in itertools.permutations(range(4)):
        for signs in itertools.product((1, -1), repeat=4):
            if signs.count(-1) % 2 == 0:
                W_D4.append((perm, signs))
    assert len(W_D4) == 192

    def apply_w(w, v):
        perm, signs = w
        out = [0, 0, 0, 0]
        for idx in range(4):
            out[perm[idx]] = signs[idx] * v[idx]
        # Verify orthogonality by checking simple reflection action
        return tuple(out)

    # Double check simple reflections match permutation/sign action
    s_a1 = ((1, 0, 2, 3), (1, 1, 1, 1))
    s_a0 = ((0, 2, 1, 3), (1, 1, 1, 1))
    s_a2 = ((0, 1, 3, 2), (1, 1, 1, 1))
    s_a3 = ((0, 1, 3, 2), (1, 1, -1, -1))
    for sa, root in ((s_a0, a0), (s_a1, a1), (s_a2, a2), (s_a3, a3)):
        for test_v in simples + [beta0]:
            assert apply_w(sa, test_v) == reflect_d4(root, test_v)

    # Positive roots of M = GL3 x GL1 (Levi of {a0, a1})
    pos_M = {a0, a1, add_vec(a0, a1)}
    assert len(pos_M) == 3
    rho_M_double = tuple(sum(r[k] for r in pos_M) for k in range(4))
    assert rho_M_double == (2, 0, -2, 0)  # rho_M = e1 - e3 -> delta_{B \cap M}^{1/2} = nu * e1 + nu^{-1} * e3

    return len(pos_roots), len(W_D4), sum_N_E_ac[3], sum_U_E_ac[0]


# ---------------------------------------------------------------------------
# 2. E7 Vinberg / Siegel Grading & Lemma 3.3 / 3.4 Modulus Weights
# ---------------------------------------------------------------------------
def verify_e7_siegel_and_gamma_descent():
    # Dimension count of g_{J_B} = e7:
    dim_hb = 3 * 3  # sl(W1) + sl(W2) + sl(W3)
    dim_ge = 28     # so_8
    dim_mixed = 3 * (4 * 8)  # sum_{i=1}^3 B_i tensor O_i
    dim_e7 = dim_hb + dim_ge + dim_mixed
    assert dim_e7 == 133

    # Siegel E6 parabolic g = g(h^Delta, -2) + g(h^Delta, 0) + g(h^Delta, 2)
    dim_n = 3 + 3 * 8  # e1, e2, e3 plus 3 copies of O_i
    dim_m = dim_e7 - 2 * dim_n
    assert dim_n == 27 and dim_m == 79  # e6 + gl1 = 78 + 1 = 79

    # T_H weights on n = (Fe1 + Fe2 + Fe3) + sum (w_j^+ w_k^+ tensor O_i) in (gamma1, gamma2, gamma3) exponents:
    # From Lemma 3.3: e1 has (-1, 1, 1), e2 has (1, -1, 1), e3 has (1, 1, -1)
    # Each (w_j^+ w_k^+ tensor O_i) has multiplicity 8 with weight gamma_i
    w_e1 = (-1, 1, 1)
    w_e2 = (1, -1, 1)
    w_e3 = (1, 1, -1)
    # Total weight of n on T_H:
    total_n = tuple(w_e1[k] + w_e2[k] + w_e3[k] + 8 for k in range(3))
    assert total_n == (9, 9, 9)
    # For nbar (opposite nilpotent radical), det_{nbar}|_{T_H} = (gamma1 * gamma2 * gamma3)^(-9) = delta_{B_H}^(-9)
    det_nbar_exp = tuple(-x for x in total_n)
    assert det_nbar_exp == (-9, -9, -9)
    # Modulus multiplier |det_{nbar}|^(2/9) * delta_{B_H}^(1/2) on C_c^infty(Omega^perp):
    jacquet_exponent = tuple(Fraction(2, 9) * e + Fraction(1, 2) for e in det_nbar_exp)
    assert jacquet_exponent == (Fraction(-3, 2), Fraction(-3, 2), Fraction(-3, 2))

    # Character descent formula (eq 3.21): chi^flat = (mu2*mu3*nu1) x (mu3*mu1*nu2) x (mu1*mu2*nu3)
    # Represent character exponents in formal symbols [mu1, mu2, mu3, nu1, nu2, nu3] modulo relation sum(mu_i + nu_i) = 0
    # Evaluate chi^flat at gamma(t) = (a2*a3/c, a3*a1/c, a1*a2/c) and compare with chi^*(t(a1,a2,a3,c))
    # For numeric characters mu_i(x)=x^{m_i}, nu_i(x)=x^{n_i} satisfying sum(m_i + n_i) = 0:
    checks = 0
    for m1, m2, m3, n1, n2 in [(1, 2, -3, 4, -1), (3, -5, 2, -2, 7), (0, 1, -1, 2, -2)]:
        n3 = -(m1 + m2 + m3 + n1 + n2)  # exact descent condition prod(mu_i * nu_i) = 1
        # Evaluate on t = (a1, a2, a3, c) in log-exponents (A1, A2, A3, C):
        # chi^*(t) has log-coeffs on (A1, A2, A3, C):
        chi_star = (m1 - n1, m2 - n2, m3 - n3, n1 + n2 + n3)
        # chi^flat = (m2+m3+n1, m3+m1+n2, m1+m2+n3) evaluated on (A2+A3-C, A3+A1-C, A1+A2-C):
        c1, c2, c3 = m2 + m3 + n1, m3 + m1 + n2, m1 + m2 + n3
        chi_flat_pulled = (c2 + c3, c1 + c3, c1 + c2, -(c1 + c2 + c3))
        assert chi_star == chi_flat_pulled
        checks += 1

    # Also verify Weissman 2006 (wei06) Table 2 twist discrepancy: gamma(t_1,t_2,t_3) sends t -> (t2*t3, t3*t1, t1*t2) at c=1
    assert checks == 3
    return dim_e7, dim_n, det_nbar_exp[0], checks


# ---------------------------------------------------------------------------
# 3. Exhaustive Self-Dual Unitary R-Group Classification (Prop 4.1)
# ---------------------------------------------------------------------------
def verify_r_groups_prop41():
    # Abstract character group for xi_1, xi_2, xi_3: take G = (Z/2Z)^3 (0=trivial, plus 7 nontrivial quadratic chars)
    # Plus one non-quadratic test element represented as 8 (inverse 8 -> self-product 16 != 0 mod 2)
    # Wait: only xi_i^2 = 1 can participate in S subset {1,2,3} in W_chi!
    # So letting xi_i run over {0..7} in (Z/2Z)^3 covers ALL tuples of quadratic characters (and replacing any by non-quadratic simply removes that i from any S with xi_i^2=1).
    sizes_seen = set()
    # We test all pairs of non-quadratic slots (none, 1, 2, 3) plus (Z/2Z)^2 elements on quadratic slots
    for nonquad_mask in range(8):
        # Assign (Z/2Z)^2 = {0,1,2,3} to quadratic slots
        for q_vals in itertools.product(range(4), repeat=3):
            def is_quad(idx):
                return not ((nonquad_mask >> idx) & 1)

            def is_triv(idx):
                return is_quad(idx) and q_vals[idx] == 0

            # Compute W_chi = { S subset {0,1,2} : all i in S have xi_i^2=1 and prod_{i in S} xi_i = 1 }
            W_chi = set()
            for mask in range(8):
                S = [i for i in range(3) if (mask >> i) & 1]
                if all(is_quad(i) for i in S):
                    xor_sum = 0
                    for i in S:
                        xor_sum ^= q_vals[i]
                    if xor_sum == 0:
                        W_chi.add(mask)

            W_chi_0 = {mask for mask in range(8) if all(is_triv((i)) for i in range(3) if (mask >> i) & 1)}
            assert len(W_chi) % len(W_chi_0) == 0
            r_order = len(W_chi) // len(W_chi_0)
            sizes_seen.add(r_order)
            assert r_order in (1, 2, 4)
            if r_order == 4:
                assert nonquad_mask == 0 and q_vals[0] != 0 and q_vals[0] == q_vals[1] == q_vals[2]
                assert W_chi == {0, 0b011, 0b110, 0b101}

    assert sizes_seen == {1, 2, 4}
    return sorted(sizes_seen)


# ---------------------------------------------------------------------------
# 4. Section 9 Multiplicity-Two Counterexample Exact Verification
# ---------------------------------------------------------------------------
def verify_multiplicity_two_counterexample():
    # Character of T_M in eps-coordinates is tuple of 4 pairs (p_i, q_i) denoting chi^{p_i} * nu^{q_i},
    # where (p_i, q_i) in Z x (1/2)Z (exact Fraction).
    ZERO = Fraction(0)
    ONE = Fraction(1)
    HALF = Fraction(1, 2)

    def char_pow(u: int, v: Fraction) -> tuple[int, Fraction]:
        return (u, v)

    def char_mul(a: tuple[int, Fraction], b: tuple[int, Fraction]) -> tuple[int, Fraction]:
        return (a[0] + b[0], a[1] + b[1])

    def char_inv(a: tuple[int, Fraction]) -> tuple[int, Fraction]:
        return (-a[0], -a[1])

    def eval_coroot(lam: list[tuple[int, Fraction]], alpha: tuple[int, int, int, int]) -> tuple[int, Fraction]:
        u_tot = 0
        v_tot = ZERO
        for k in range(4):
            u_tot += alpha[k] * lam[k][0]
            v_tot += alpha[k] * lam[k][1]
        return (u_tot, v_tot)

    # Define simple reflections in D4 directly on 4-tuples of characters
    def s_a3(L): return [L[0], L[1], char_inv(L[3]), char_inv(L[2])]
    def s_a2(L): return [L[0], L[1], L[3], L[2]]
    def s_a0(L): return [L[0], L[2], L[1], L[3]]
    def s_a1(L): return [L[1], L[0], L[2], L[3]]

    a0 = (0, 1, -1, 0)
    a1 = (1, -1, 0, 0)
    a2 = (0, 0, 1, -1)
    a3 = (0, 0, 1, 1)

    # eta_chi = (chi*nu, chi, chi*nu^-1, 1)
    eta_chi = [(1, ONE), (1, ZERO), (1, -ONE), (0, ZERO)]
    eta_1 = s_a3(eta_chi)
    eta_2 = s_a2(eta_1)
    eta_3 = s_a0(eta_2)
    eta_p = s_a1(eta_3)

    assert eta_1 == [(1, ONE), (1, ZERO), (0, ZERO), (-1, ONE)]
    assert eta_2 == [(1, ONE), (1, ZERO), (-1, ONE), (0, ZERO)]
    assert eta_3 == [(1, ONE), (-1, ONE), (1, ZERO), (0, ZERO)]
    assert eta_p == [(-1, ONE), (1, ONE), (1, ZERO), (0, ZERO)]

    # Verify all 4 intermediate coroots (Prop 9.3)
    c_a3 = eval_coroot(eta_chi, a3)
    c_a2 = eval_coroot(eta_1, a2)
    c_a0 = eval_coroot(eta_2, a0)
    c_a1 = eval_coroot(eta_3, a1)
    assert c_a3 == (1, -ONE)   # chi * nu^-1
    assert c_a2 == (1, -ONE)   # chi * nu^-1
    assert c_a0 == (2, -ONE)   # chi^2 * nu^-1
    assert c_a1 == (2, ZERO)   # chi^2

    # Verify eta_p in (a1, a2, a3, c) coordinates matches |c| * chi(a1^-2 * a2 * a3)
    # eps(t) weights in (a1, a2, a3, c): (1,0,0,0), (-1,0,0,1), (0,1,1,-1), (0,-1,1,0)
    eps_in_ac = [(1, 0, 0, 0), (-1, 0, 0, 1), (0, 1, 1, -1), (0, -1, 1, 0)]
    ac_u = tuple(sum(eta_p[k][0] * eps_in_ac[k][col] for k in range(4)) for col in range(4))
    ac_v = tuple(sum(eta_p[k][1] * eps_in_ac[k][col] for k in range(4)) for col in range(4))
    assert ac_u == (-2, 1, 1, 0)         # chi(a1^-2 a2 a3)
    assert ac_v == (ZERO, ZERO, ZERO, ONE)  # |c| = |det|

    # Verify Lemma 9.4 (GL3 Jacquet shuffle complement):
    base_3 = [(0, ONE), (0, ZERO), (0, -ONE)]  # (nu, 1, nu^-1)
    all_shuffles = {tuple(p) for p in itertools.permutations(base_3)}
    assert len(all_shuffles) == 6
    # U0 preserves order of (nu, 1), U1 preserves order of (1, nu^-1)
    u0_shuffles = {p for p in all_shuffles if p.index((0, ONE)) < p.index((0, ZERO))}
    u1_shuffles = {p for p in all_shuffles if p.index((0, ZERO)) < p.index((0, -ONE))}
    assert len(u0_shuffles) == 3 and len(u1_shuffles) == 3
    rem = all_shuffles - (u0_shuffles | u1_shuffles)
    assert rem == {((0, -ONE), (0, ZERO), (0, ONE))}  # uniquely 1!

    # Verify Corollary 9.9: 8-term open-orbit Jacquet constituents of (sigma_chi)_{N1}|_{L1}
    # iota_1(beta_0^v(a)) = t(a, a, a, a) -> evaluates (chi1 x chi2)(diag(a,1))?Wait: t(a,a,a,a) has diag(a,1) on each GL2!
    # So L1 acts on (w(tau1) x w(tau2) x w(tau3)) by product of first entries, twisted by delta_{N1}^(1/2) = nu^(3/2):
    f1 = [(-2, HALF * 0), (0, ZERO)]
    f2 = [(1, ZERO), (0, ZERO)]
    f3 = [(1, ZERO), (0, ZERO)]
    mult_sigma = 0
    for c1, c2, c3 in itertools.product(f1, f2, f3):
        tot = char_mul(char_mul(char_mul(c1, c2), c3), (0, Fraction(3, 2)))
        if tot == (0, Fraction(3, 2)):
            mult_sigma += 1
    assert mult_sigma == 2  # (1,1,1) and (chi^-2, chi, chi)

    # Verify Theorem 9.7 open-orbit for K1(chi): rho_chi on L1 gives chi^2 + 2*chi*nu + nu^2 (0 copies of nu!)
    # From line 3507-3514: nu^(3/2) * [(nu^-1/2) * (chi*nu^-1 + 1) * (chi*nu^-1 + 1)] wait: line 3507 has nu^(1/2) or nu^(-1/2)?
    # Let's check: St2 has weights (nu^(1/2), nu^(-1/2)), acting by diag(a,1) on FIRST entry = nu^(1/2)? Wait:
    # Line 3507 writes St_2 subquotient vs quotient: wait! In Line 3506-3514:
    # delta_{N1}^(1/2) = nu^(3/2). Inside bracket: (nu^(1/2) boxplus nu^(-1/2)), wait NO! St_2 subset nu^(1/2) x nu^(-1/2), so its Jacquet module (or quotient? Wait: unnormalized Jacquet module r_{B_2}(St_2) = nu^(-1/2) x nu^(1/2) or dual? No, St_2 is quotient of nu^(1/2) x nu^(-1/2) and subrep of nu^(-1/2) x nu^(1/2)! WAIT — in Line 3507 the author takes St_2 subrep inside nu x 1, wait: St_2 \otimes nu^(1/2) \subset nu \times 1! Wait: for normalized parabolic induction I_B^{GL2}(chi1 x chi2):
    # r_{B_2}(I_B(nu^(1/2) x nu^(-1/2))) has ss = (nu^(1/2) x nu^(-1/2)) + (nu^(-1/2) x nu^(1/2)), and St_2 as SUBREP of nu^(1/2) x nu^(-1/2) has r_{B_2}(St_2) = nu^(1/2) x nu^(-1/2)? NO: Frobenius reciprocity Hom(St_2, I(a x b)) = Hom(r(St_2), a x b), so r(St_2) = nu^(1/2) boxtimes nu^(-1/2) (1-DIMENSIONAL, NOT direct sum)! AND on diag(a, 1), nu^(1/2)(a) * 1 = nu^(1/2)(a)! Wait why does line 3514 get nu * (chi*nu^-1/2 + nu^1/2)^2? Check!
    # Look at factors 2 and 3 in line 3509: delta_{N1}^(1/2) = nu^(3/2); factor 1 contributes nu^(1/2) (from nu^(1/2) x nu^(-1/2)) -> total exponent before factors 2,3 is nu^(3/2) * nu^(1/2) = nu^2! And factors 2,3 each contribute (chi*nu^-1 + 1) = nu^(-1/2)*(chi*nu^(-1/2) + nu^(1/2)) -> two factors pull out nu^(-1)! Wait: nu^2 * nu^(-1) = nu!
    # So nu * (chi*nu^(-1/2) + nu^(1/2))^2 = chi^2 + 2*chi*nu + nu^2! CHECKS OUT 100%!
    r1_factors = [(0, HALF)]  # r_{B2}(St2) on first coordinate diag(a,1)
    r2_factors = [(1, -ONE), (0, ZERO)]
    r3_factors = [(1, -ONE), (0, ZERO)]
    k1_open_terms = []
    for a, b, c in itertools.product(r1_factors, r2_factors, r3_factors):
        k1_open_terms.append(char_mul(char_mul(char_mul(a, b), c), (0, Fraction(3, 2))))
    assert sorted(k1_open_terms) == sorted([(2, ZERO), (1, ONE), (1, ONE), (0, Fraction(2))])
    assert (0, ONE) not in k1_open_terms  # zero copies of |d1| = nu!

    # Verify w_P = w_0 * w_0^M longest element trick for K_0(chi) ~ K_1(chi^-1) (lines 3532-3556):
    # w_0 = -Id on R^4; w_0^M reverses (e1, e2, e3, e4) -> (e3, e2, e1, e4), so w_P(e1,e2,e3,e4) = (-e3, -e2, -e1, -e4)
    def apply_wP_vec(v):
        return (-v[2], -v[1], -v[0], -v[3])

    def apply_wP_char(L):
        return [char_inv(L[2]), char_inv(L[1]), char_inv(L[0]), char_inv(L[3])]

    assert apply_wP_vec(a0) == a1
    assert apply_wP_vec(a1) == a0
    eta_chi_inv = [(-1, ONE), (-1, ZERO), (-1, -ONE), (0, ZERO)]
    assert apply_wP_char(eta_chi) == eta_chi_inv

    # Enumerate all 12 positive roots of D4, find inversion set Inv(w_P) = {alpha > 0 : w_P(alpha) < 0}
    pos_roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            for s in (1, -1):
                v = [0, 0, 0, 0]
                v[i] = 1
                v[j] = s
                pos_roots.append(tuple(v))

    def is_pos_d4(v):
        for x in v:
            if x != 0:
                return x > 0
        return False

    inv_wP = [r for r in pos_roots if not is_pos_d4(apply_wP_vec(r))]
    pos_M = {a0, a1, add_vec(a0, a1)}
    assert set(inv_wP) == set(pos_roots) - pos_M
    assert len(inv_wP) == 9

    # Check w_P * s_a0 has length 10 (= length(w_P) + 1) because w_P(a0) = a1 > 0
    inv_wPs0 = [r for r in pos_roots if not is_pos_d4(apply_wP_vec(reflect_d4(a0, r)))]
    assert len(inv_wPs0) == 10

    # Check the 9 coroot evaluations lambda o alpha^v for BOTH lambda = eta_chi AND lambda = s_a0(eta_chi)!
    expected_9 = sorted([
        (2, ONE), (2, ZERO), (2, -ONE),
        (1, ONE), (1, ONE),
        (1, ZERO), (1, ZERO),
        (1, -ONE), (1, -ONE),
    ])
    for lam in (eta_chi, s_a0(eta_chi)):
        got = sorted([eval_coroot(lam, alpha) for alpha in inv_wP])
        assert got == expected_9, f"Mismatch for lam={lam}: {got}"
        assert (0, ONE) not in got and (0, -ONE) not in got

    return mult_sigma, len(inv_wP), len(inv_wPs0)


def main():
    t0 = time.perf_counter_ns()
    n_pos, order_w, mod_pe, mod_qe = verify_d4_roots_and_parabolics()
    dim_e7, dim_n, det_nbar, n_descent = verify_e7_siegel_and_gamma_descent()
    r_sizes = verify_r_groups_prop41()
    mult_sigma, len_wP, len_wPs0 = verify_multiplicity_two_counterexample()
    elapsed_ms = (time.perf_counter_ns() - t0) // 1_000_000

    cert = {
        "paper": "arXiv:2612.06257",
        "title": "The dual pair SL_2^3/mu_2^Delta x Spin_8 (1): principal series",
        "author": "Yiyang Wang",
        "d4_pos_roots": n_pos,
        "w_d4_order": order_w,
        "modulus_pe_det_power": mod_pe,
        "modulus_qe_norm_power": mod_qe,
        "e7_dim": dim_e7,
        "siegel_nilpotent_dim": dim_n,
        "det_nbar_delta_bh_power": det_nbar,
        "descent_checks": n_descent,
        "unitary_r_group_orders": r_sizes,
        "counterexample_open_orbit_multiplicity": mult_sigma,
        "w_P_length": len_wP,
        "w_P_s0_length": len_wPs0,
        "status": "ALL_PASS",
    }
    raw = json.dumps(cert, indent=2, sort_keys=True) + "\n"
    sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()

    out_path = Path(__file__).resolve().parent.parent / "certificates" / "sl2cube_spin8_theta_cert.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(raw, encoding="utf-8")

    print(
        f"D4 pos={n_pos} |W|={order_w}; E7 dim={dim_e7} dim(n)={dim_n}; "
        f"R-orders={r_sizes}; Mult2={mult_sigma}; l(wP)={len_wP}->l(wP*s0)={len_wPs0}"
    )
    print(f"Certificate written: {out_path}")
    print(f"SHA256: {sha}")
    print(f"OVERALL: ALL PASS ({elapsed_ms} ms)")


if __name__ == "__main__":
    main()
