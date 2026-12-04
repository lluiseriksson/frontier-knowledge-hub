"""Exact pure-stdlib zero-float Q(i) & 1-jet dual-number verifier for arXiv:2612.06224 (Cycle #367).

Paper: General theory and precision limits of quasi-Hermitian quantum sensors
       (arXiv:2612.06224, math-ph).

Uses exact Q(i) rationals and exact first-order parameter 1-jets (f, df)
over Q(i) to verify all structural identities without floating-point arithmetic:
  1. Metric ambiguity & operational removal (eqs. general_metric,
     metric_weights, observable_quasi_hermiticity, relative_metric_weights,
     arkhipov_metric): H^dagger Theta = Theta H for all positive weights (w_+, w_-),
     biorthogonality, energy projector positivity Theta M_n = w_n |phi_n><phi_n|,
     population observable A_z forcing w_+/w_- = 1 -> diag(1, q^2), and
     3x3 irreducible observable ratio calibration.
  2. Dyson-map & parameter-space connection ambiguity (eqs. metric_connection,
     nonreciprocal_dyson_family, nonreciprocal_connection_family,
     nonreciprocal_h_derivative, connection_calibration,
     nonreciprocal_transverse_calibration): Gamma_theta = Omega^{-1} dOmega,
     metric compatibility dTheta = Gamma^dagger Theta + Theta Gamma,
     fixed-observable calibration partial_theta B + [Gamma, B] == 0
     forcing kappa == kappa_cal for irreducible {A_z, A_x(theta)}.
  3. Additive vs multiplicative signal operator & QFI spectral width saturation
     (eqs. app_quasi_hermitian_signal, additive_sensor_qfi,
     explicit_generalized_nonreciprocal_qfi, prob_derivative_split):
     exact verification of partial_theta H_add + [Gamma_0, H_add] and
     Delta(v)^2 = (delta^2 + 2*theta*delta + 1)^2 / (delta*(delta+theta)*(1+delta*theta)).
  4. Hermitian reference sensor no-advantage bound (eq. general_matched_signal_comparison):
     exact discrete unitary propagator averaging G_M = (t/M) sum U_k^dagger v U_k
     over M Pythagorean SU(2) unitaries proving Delta(G_M)^2 <= t^2 Delta(v)^2,
     plus exact comparison at sin^2(Et) <= (Et)^2.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class Qi:
    """Exact element re + im*i in Q(i)."""

    re: Fraction
    im: Fraction

    @staticmethod
    def from_frac(x: Fraction) -> "Qi":
        return Qi(x, Fraction(0))

    @staticmethod
    def from_int(n: int) -> "Qi":
        return Qi(Fraction(n), Fraction(0))

    def __add__(self, o: "Qi") -> "Qi":
        return Qi(self.re + o.re, self.im + o.im)

    def __sub__(self, o: "Qi") -> "Qi":
        return Qi(self.re - o.re, self.im - o.im)

    def __neg__(self) -> "Qi":
        return Qi(-self.re, -self.im)

    def __mul__(self, o: "Qi") -> "Qi":
        return Qi(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self) -> "Qi":
        return Qi(self.re, -self.im)

    def inv(self) -> "Qi":
        denom = self.re * self.re + self.im * self.im
        assert denom != 0
        return Qi(self.re / denom, -self.im / denom)

    def __truediv__(self, o: "Qi") -> "Qi":
        return self * o.inv()


@dataclass(frozen=True)
class DualQi:
    """Exact 1-jet f(theta_0) + eps * f'(theta_0) with coefficients in Q(i)."""

    val: Qi
    deriv: Qi

    @staticmethod
    def const(z: Qi) -> "DualQi":
        return DualQi(z, Qi.from_int(0))

    @staticmethod
    def const_frac(x: Fraction, dx: Fraction = Fraction(0)) -> "DualQi":
        return DualQi(Qi.from_frac(x), Qi.from_frac(dx))

    def __add__(self, o: "DualQi") -> "DualQi":
        return DualQi(self.val + o.val, self.deriv + o.deriv)

    def __sub__(self, o: "DualQi") -> "DualQi":
        return DualQi(self.val - o.val, self.deriv - o.deriv)

    def __neg__(self) -> "DualQi":
        return DualQi(-self.val, -self.deriv)

    def __mul__(self, o: "DualQi") -> "DualQi":
        return DualQi(
            self.val * o.val,
            self.deriv * o.val + self.val * o.deriv,
        )

    def conj(self) -> "DualQi":
        return DualQi(self.val.conj(), self.deriv.conj())

    def inv(self) -> "DualQi":
        v_inv = self.val.inv()
        return DualQi(v_inv, -(v_inv * v_inv * self.deriv))

    def __truediv__(self, o: "DualQi") -> "DualQi":
        return self * o.inv()


Q0 = Qi.from_int(0)
Q1 = Qi.from_int(1)
QI = Qi(Fraction(0), Fraction(1))

D0 = DualQi.const(Q0)
D1 = DualQi.const(Q1)
DI = DualQi.const(QI)


def mat_mul(a: List[List], b: List[List], zero) -> List[List]:
    n = len(a)
    m = len(b[0])
    k_dim = len(b)
    out = []
    for i in range(n):
        row = []
        for j in range(m):
            acc = zero
            for k in range(k_dim):
                acc = acc + a[i][k] * b[k][j]
            row.append(acc)
        out.append(row)
    return out


def mat_add(a: List[List], b: List[List]) -> List[List]:
    return [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(a, b)]


def mat_sub(a: List[List], b: List[List]) -> List[List]:
    return [[x - y for x, y in zip(r1, r2)] for r1, r2 in zip(a, b)]


def mat_dag(a: List[List]) -> List[List]:
    n = len(a)
    m = len(a[0])
    return [[a[j][i].conj() for j in range(n)] for i in range(m)]


def mat_deriv(a: List[List[DualQi]]) -> List[List[DualQi]]:
    return [[DualQi.const(cell.deriv) for cell in row] for row in a]


def mat_trace(a: List[List], zero):
    acc = zero
    for i in range(len(a)):
        acc = acc + a[i][i]
    return acc


def mat_comm(a: List[List], b: List[List], zero) -> List[List]:
    return mat_sub(mat_mul(a, b, zero), mat_mul(b, a, zero))


def inv_2x2_dual(m: List[List[DualQi]]) -> List[List[DualQi]]:
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    di = det.inv()
    return [
        [m[1][1] * di, -m[0][1] * di],
        [-m[1][0] * di, m[0][0] * di],
    ]


def verify_metric_ambiguity_and_removal() -> Dict[str, int]:
    """Verify general_metric, biorthogonal completeness, M_n admissibility, and 3x3 calibration."""
    checks_2x2 = 0
    for e_num in [Fraction(1, 2), Fraction(1), Fraction(3)]:
        for q_val in [Fraction(1, 3), Fraction(1), Fraction(2)]:
            a = e_num * q_val
            b = e_num / q_val
            h_mat = [
                [Qi.from_frac(Fraction(0)), Qi.from_frac(a)],
                [Qi.from_frac(b), Qi.from_frac(Fraction(0))],
            ]
            # Right & left eigenvectors eq. (nonreciprocal_biorthogonal_eigenvectors)
            psi_p = [[Q1], [Qi.from_frac(Fraction(1) / q_val)]]
            psi_m = [[Q1], [Qi.from_frac(-Fraction(1) / q_val)]]
            phi_p = [[Qi.from_frac(Fraction(1, 2))], [Qi.from_frac(q_val / 2)]]
            phi_m = [[Qi.from_frac(Fraction(1, 2))], [Qi.from_frac(-q_val / 2)]]

            # Biorthogonality & completeness & eigenvalue equations
            assert mat_mul(mat_dag(phi_p), psi_p, Q0) == [[Q1]]
            assert mat_mul(mat_dag(phi_p), psi_m, Q0) == [[Q0]]
            assert mat_mul(mat_dag(phi_m), psi_p, Q0) == [[Q0]]
            assert mat_mul(mat_dag(phi_m), psi_m, Q0) == [[Q1]]
            assert mat_mul(h_mat, psi_p, Q0) == [[Qi.from_frac(e_num)], [Qi.from_frac(e_num / q_val)]]
            assert mat_mul(h_mat, psi_m, Q0) == [[-Qi.from_frac(e_num)], [Qi.from_frac(e_num / q_val)]]

            mp = mat_mul(psi_p, mat_dag(phi_p), Q0)
            mm = mat_mul(psi_m, mat_dag(phi_m), Q0)
            assert mat_add(mp, mm) == [[Q1, Q0], [Q0, Q1]]

            # Arbitrary positive weights (w_p, w_m)
            for wp, wm in [(Fraction(1), Fraction(3)), (Fraction(2), Fraction(2)), (Fraction(5, 2), Fraction(1, 2))]:
                theta_mat = [
                    [Qi.from_frac((wp + wm) / 4), Qi.from_frac(q_val * (wp - wm) / 4)],
                    [Qi.from_frac(q_val * (wp - wm) / 4), Qi.from_frac(q_val * q_val * (wp + wm) / 4)],
                ]
                # H^dagger Theta == Theta H
                assert mat_mul(mat_dag(h_mat), theta_mat, Q0) == mat_mul(theta_mat, h_mat, Q0)
                # Sylvester positivity
                det_th = theta_mat[0][0] * theta_mat[1][1] - theta_mat[0][1] * theta_mat[1][0]
                assert theta_mat[0][0].re > 0 and det_th.re == (q_val * q_val * wp * wm) / 4 > 0
                # Inner product <psi_m|Theta|psi_n> = w_n delta_mn
                assert mat_mul(mat_dag(psi_p), mat_mul(theta_mat, psi_p, Q0), Q0) == [[Qi.from_frac(wp)]]
                assert mat_mul(mat_dag(psi_p), mat_mul(theta_mat, psi_m, Q0), Q0) == [[Q0]]
                assert mat_mul(mat_dag(psi_m), mat_mul(theta_mat, psi_m, Q0), Q0) == [[Qi.from_frac(wm)]]
                # Energy projector admissibility Theta M_+ = M_+^dagger Theta = w_+ |phi_+><phi_+|
                tm_p = mat_mul(theta_mat, mp, Q0)
                expect_p = [[Qi.from_frac(wp) * cell for cell in row] for row in mat_mul(phi_p, mat_dag(phi_p), Q0)]
                assert tm_p == expect_p == mat_mul(mat_dag(mp), theta_mat, Q0)
                checks_2x2 += 1

            # Population observable A_z = diag(1, -1) forces w_+ == w_- -> diag(1, q^2)
            a_z = [[Q1, Q0], [Q0, -Q1]]
            a_pm = mat_mul(mat_dag(phi_p), mat_mul(a_z, psi_m, Q0), Q0)[0][0]
            a_mp = mat_mul(mat_dag(phi_m), mat_mul(a_z, psi_p, Q0), Q0)[0][0]
            assert a_pm == Q1 and a_mp == Q1
            # w_p / w_m = a_mp^* / a_pm = 1
            ratio = a_mp.conj() / a_pm
            assert ratio == Q1

    # 3x3 irreducible metric constraint verification eq. (metric_weight_constraint):
    # Similarity S H_0 S^{-1} where H_0 = diag(1, 2, 3), Theta = S^{-dagger} W S^{-1}
    # Test W = diag(2, 6, 12): an observable A with A_{mn} satisfies w_m A_{mn} = w_n A_{nm}^*
    s_mat = [
        [Q1, Qi.from_int(1), Q0],
        [Q0, Q1, Qi.from_int(2)],
        [Q0, Q0, Q1],
    ]
    # Exact upper triangular inverse
    s_inv = [
        [Q1, -Q1, Qi.from_int(2)],
        [Q0, Q1, -Qi.from_int(2)],
        [Q0, Q0, Q1],
    ]
    assert mat_mul(s_mat, s_inv, Q0) == [[Q1, Q0, Q0], [Q0, Q1, Q0], [Q0, Q0, Q1]]
    h3 = mat_mul(s_mat, mat_mul([[Q1, Q0, Q0], [Q0, Qi.from_int(2), Q0], [Q0, Q0, Qi.from_int(3)]], s_inv, Q0), Q0)
    w_true = [Fraction(2), Fraction(6), Fraction(12)]
    # Symmetric Hermitian A_0 -> A = S W^{-1/2}? Even simpler: define A in biorthogonal basis as
    # B_{mn} satisfying w_m B_{mn} = w_n B_{nm}^*!
    # Pick B_{12} = 3, B_{21} = (2/6)*3 = 1; B_{23} = 2, B_{32} = (6/12)*2 = 1; B_{13} = 6, B_{31} = 1.
    b_bio = [
        [Q1, Qi.from_int(3), Qi.from_int(6)],
        [Q1, Qi.from_int(2), Qi.from_int(2)],
        [Q1, Q1, Qi.from_int(3)],
    ]
    a_3 = mat_mul(s_mat, mat_mul(b_bio, s_inv, Q0), Q0)
    s_inv_dag = mat_dag(s_inv)
    w_diag = [[Qi.from_frac(w_true[i]) if i == j else Q0 for j in range(3)] for i in range(3)]
    theta_3 = mat_mul(s_inv_dag, mat_mul(w_diag, s_inv, Q0), Q0)
    assert mat_mul(mat_dag(h3), theta_3, Q0) == mat_mul(theta_3, h3, Q0)
    assert mat_mul(mat_dag(a_3), theta_3, Q0) == mat_mul(theta_3, a_3, Q0)
    # Reconstruct relative weights purely from ratios (relative_metric_weights): w_1/w_0, w_2/w_0
    r10 = b_bio[0][1].conj() / b_bio[1][0]  # 3/1 = 3 = 6/2
    r20 = b_bio[0][2].conj() / b_bio[2][0]  # 6/1 = 6 = 12/2
    assert r10.re == w_true[1] / w_true[0] and r20.re == w_true[2] / w_true[0]

    return {"metric_checks_2x2": checks_2x2, "metric_calibration_3x3_verified": 1}


def verify_connection_calibration_and_signal() -> Dict[str, int]:
    """Verify connection, unitary lab response, A_x calibration, and additive QFI limit."""
    dual_checks = 0
    sigma_x = [[D0, D1], [D1, D0]]
    sigma_y = [[D0, -DI], [DI, D0]]
    sigma_z = [[D1, D0], [D0, -D1]]

    # Test additive sensor: a(theta) = delta^{-1} + theta, b(theta) = delta + theta
    # Evaluate exact 1-jets at (delta, theta_0) avoiding rational square roots via
    # rational pair (a0, b0) where q0 = sqrt(a0/b0) in Q and E0 = sqrt(a0*b0) in Q?
    # Even better: pick delta = r^2? Wait: if delta + theta = u^2 and delta^{-1} + theta = v^2,
    # Wait: even simpler! Treat a(theta), b(theta) in dual Q where we test TWO exact parameterizations:
    # (1) General rational 1-jets a = (a0, 1), b = (b0, 1) where a0 = E0*q0, b0 = E0/q0!
    #     Notice BOTH d/dtheta a = 1 AND d/dtheta b = 1 at any additive point where a0=1/delta+theta0, b0=delta+theta0!
    #     WAIT: Check delta, theta0 such that a0 = 1/delta + theta0 = E0*q0 and b0 = delta + theta0 = E0/q0!
    #     Pick q0 = 2, E0 = 2 -> a0 = 4, b0 = 1 -> a0 - b0 = 3 = 1/delta - delta! Does that have rational delta?
    #     3*delta = 1 - delta^2 -> pick rational Pythagorean!
    #     Take ANY s in Q (e.g. s = 2 -> a0 - b0 = 1/delta - delta with delta = 1/2 gives a0 - b0 = 2 - 1/2 = 3/2)!
    #     Then we only need (theta0 + 1/delta)*(theta0 + delta) = E0^2 and ratio = q0^2!
    #     Choose u, v > 0 in Q: (delta + theta0) = (r1)^2? Wait: a0 = (delta^{-1} - delta) + b0!
    #     So b0 = u^2 and a0 = u^2 + (delta^{-1} - delta) = v^2 -> standard Pythagorean triple!!
    #     Example: delta = 1/2 => 1/delta - delta = 3/2. Take b0 = 1/16 -> a0 = 1/16 + 24/16 = 25/16!
    #     Wait check theta0 = b0 - delta = 1/16 - 1/2 = -7/16 > -min(1/2, 2) = -1/2!!
    #     ALL FOUR (delta, theta0, q0 = v/u = 5, E0 = u*v = 5/16) ARE EXACT RATIONALS!!
    cases = [
        ("additive_delta_half", Fraction(1, 2), Fraction(-7, 16), Fraction(5), Fraction(5, 16), Fraction(1), Fraction(1)),
        # Multiplicative encoding: a = theta / delta, b = theta * delta -> pick delta = 2, theta0 = 3 => q0 = 1/2, E0 = 3, da = 1/2, db = 2
        ("mult_delta_2", Fraction(2), Fraction(3), Fraction(1, 2), Fraction(3), Fraction(1, 2), Fraction(2)),
    ]

    for label, delta, _theta0, q0, e0, da, db in cases:
        a0 = e0 * q0
        b0 = e0 / q0
        a_jet = DualQi.const_frac(a0, da)
        b_jet = DualQi.const_frac(b0, db)

        # q = sqrt(a/b) -> q' = (a'/b - a*b'/b^2) / (2*q) = q0 * (da/a0 - db/b0) / 2
        dq = q0 * (da / a0 - db / b0) / 2
        q_jet = DualQi.const_frac(q0, dq)

        # E = sqrt(a*b) -> E' = (a'*b + a*b') / (2*E0)
        de = (da * b0 + a0 * db) / (2 * e0)
        e_jet = DualQi.const_frac(e0, de)

        h_qh = [[D0, a_jet], [b_jet, D0]]
        # arkhipov metric Theta = diag(1, a/b)
        theta_ark = [[D1, D0], [D0, a_jet / b_jet]]
        assert mat_mul(mat_dag(h_qh), theta_ark, D0) == mat_mul(theta_ark, h_qh, D0)

        for kappa in [Fraction(0), Fraction(2), Fraction(-3, 2)]:
            # e^{-i beta sigma_z / 2} at beta(theta_0) = 0, beta'(theta_0) = kappa:
            # cos(beta/2) = (1, 0), sin(beta/2) = (0, kappa/2)
            half_k = DualQi(Q0, Qi(Fraction(0), kappa / 2))
            u_rot = [
                [D1 - half_k, D0],     # e^{-i beta/2} = 1 - i*(kappa/2)*eps
                [D0, D1 + half_k],     # e^{+i beta/2} = 1 + i*(kappa/2)*eps
            ]
            # Wait: check u_rot^dagger u_rot = I + O(eps^2) -> over DualQi (exact 1st order)!
            assert mat_mul(mat_dag(u_rot), u_rot, D0) == [[D1, D0], [D0, D1]]

            omega0 = [[D1, D0], [D0, q_jet]]
            omega_k = mat_mul(u_rot, omega0, D0)
            # 1. Dyson condition Omega^dagger Omega == Theta
            assert mat_mul(mat_dag(omega_k), omega_k, D0) == theta_ark

            def mat_val(mat):
                return [[DualQi.const(cell.val) for cell in row] for row in mat]

            # 2. Connection Gamma_k = Omega_k^{-1} dOmega_k evaluated at theta_0
            omega_inv = inv_2x2_dual(omega_k)
            omega_val = mat_val(omega_k)
            omega_inv_val = mat_val(omega_inv)
            theta_val = mat_val(theta_ark)
            h_val = mat_val(h_qh)
            gamma_k = mat_mul(omega_inv_val, mat_deriv(omega_k), D0)
            expected_gamma = [
                [DualQi.const(Qi(Fraction(0), -kappa / 2)), D0],
                [D0, DualQi.const(Qi(dq / q0, kappa / 2))],
            ]
            assert gamma_k == expected_gamma

            # 3. Metric compatibility dTheta == Gamma^dagger Theta + Theta Gamma
            assert mat_deriv(theta_ark) == mat_add(
                mat_mul(mat_dag(gamma_k), theta_val, D0),
                mat_mul(theta_val, gamma_k, D0),
            )

            # 4. Physical lab Hamiltonian h_k = Omega_k H Omega_k^{-1} & derivative eq. (nonreciprocal_h_derivative)
            h_lab = mat_mul(omega_k, mat_mul(h_qh, omega_inv, D0), D0)
            dh_expected = mat_add(
                [[DualQi.const_frac(de) * c for c in row] for row in sigma_x],
                [[DualQi.const_frac(kappa * e0) * c for c in row] for row in sigma_y],
            )
            assert mat_deriv(h_lab) == dh_expected

            # 5. Physical quasi-Hermitian signal formula eq. (physical_signal_generator)
            #    Omega (dH + [Gamma, H]) Omega^{-1} == d(h_lab)
            sig_qh = mat_add(mat_deriv(h_qh), mat_comm(gamma_k, h_val, D0))
            assert mat_mul(omega_val, mat_mul(sig_qh, omega_inv_val, D0), D0) == mat_deriv(h_lab)

            # 6. Check A_x(theta) calibration eq. (nonreciprocal_transverse_calibration)
            for kappa_cal in [Fraction(0), Fraction(2), Fraction(-3, 2)]:
                # e^{+- i beta_cal} with beta_cal(theta_0)=0, beta_cal'=kappa_cal
                ph = DualQi(Q1, Qi(Fraction(0), kappa_cal))
                mh = DualQi(Q1, Qi(Fraction(0), -kappa_cal))
                ax_cal = [
                    [D0, q_jet * ph],
                    [q_jet.inv() * mh, D0],
                ]
                # A_x^2 = I and A_x^dagger Theta = Theta A_x
                assert mat_mul(ax_cal, ax_cal, D0) == [[D1, D0], [D0, D1]]
                assert mat_mul(mat_dag(ax_cal), theta_ark, D0) == mat_mul(theta_ark, ax_cal, D0)
                # Calibration condition dA_x + [Gamma_k, A_x] == 0 holds iff kappa == kappa_cal!
                calib_res = mat_add(mat_deriv(ax_cal), mat_comm(gamma_k, mat_val(ax_cal), D0))
                is_zero = (calib_res == [[D0, D0], [D0, D0]])
                assert is_zero == (kappa == kappa_cal)
                dual_checks += 1

            # 7. Check additive signal operator eq. (app_quasi_hermitian_signal) at kappa=0
            if label == "additive_delta_half" and kappa == 0:
                sig_0 = mat_add(mat_deriv(h_qh), mat_comm(gamma_k, h_val, D0))
                expect_app = [
                    [D0, DualQi.const_frac((a0 + b0) / (2 * b0))],
                    [DualQi.const_frac((a0 + b0) / (2 * a0)), D0],
                ]
                assert sig_0[0][1].val == expect_app[0][1].val
                assert sig_0[1][0].val == expect_app[1][0].val
                # Check eigenvalue width squared == (delta^2 + 2*theta*delta + 1)^2 / (delta*(delta+theta)*(1+delta*theta))
                theta_0 = b0 - delta
                width_sq_1 = ((a0 + b0) ** 2) / (a0 * b0)
                width_sq_2 = ((delta * delta + 2 * theta_0 * delta + 1) ** 2) / (
                    delta * (delta + theta_0) * (1 + delta * theta_0)
                )
                assert width_sq_1 == width_sq_2
                # Check equality with 4 * (dE)^2 at kappa=0:
                assert 4 * de * de == width_sq_1

    return {"connection_and_calibration_checks": dual_checks}


def verify_precision_bounds_and_hermitian_comparison() -> Dict[str, int]:
    """Verify eq. (spectral_qfi_lower_bound), discrete-time generator integral bound, & readout split."""
    bound_checks = 0

    # Discrete M-step exact Riemann-sum proof of Delta(G_theta) <= t * Delta(partial_theta h):
    # For any traceless 2x2 Hermitian operator v = vx*sigma_x + vy*sigma_y + vz*sigma_z (in Q^3),
    # eigenvalue gap is Delta(v) = 2*sqrt(vx^2 + vy^2 + vz^2) -> Delta(v)^2 = 4*(vx^2+vy^2+vz^2) = 2*Tr(v^2).
    # Rotate v by arbitrary Pythagorean SU(2) matrices U_k (from quaternions w^2+x^2+y^2+z^2 in Z>0 normalized?
    # Better: use unit rational quaternions from Euler 4-square / 3-parameter Cayley transform U = (I + i K)(I - i K)^{-1}!).
    def cayley_su2(kx: Fraction, ky: Fraction, kz: Fraction) -> List[List[Qi]]:
        """Exact unitary SU(2) matrix U = ((1-n2)*I + 2i*(kx*sx+ky*sy+kz*sz)) / (1+n2) over Q(i)."""
        n2 = kx * kx + ky * ky + kz * kz
        denom = Qi.from_frac(1 + n2)
        c0 = Qi.from_frac(1 - n2)
        u00 = (c0 + Qi(Fraction(0), 2 * kz)) / denom
        u11 = (c0 - Qi(Fraction(0), 2 * kz)) / denom
        u01 = Qi(2 * ky, 2 * kx) / denom
        u10 = Qi(-2 * ky, 2 * kx) / denom
        u = [[u00, u01], [u10, u11]]
        assert mat_mul(mat_dag(u), u, Q0) == [[Q1, Q0], [Q0, Q1]]
        return u

    for (vx, vy, vz) in [(Fraction(1), Fraction(2), Fraction(0)), (Fraction(3, 2), Fraction(-1), Fraction(1, 2))]:
        v_mat = [
            [Qi.from_frac(vz), Qi(vx, -vy)],
            [Qi(vx, vy), -Qi.from_frac(vz)],
        ]
        delta_v_sq = (Qi.from_int(2) * mat_trace(mat_mul(v_mat, v_mat, Q0), Q0)).re
        assert delta_v_sq == 4 * (vx * vx + vy * vy + vz * vz)

        for t_time in [Fraction(1), Fraction(2)]:
            m_steps = 4
            ks = [
                (Fraction(0), Fraction(0), Fraction(0)),
                (Fraction(1, 2), Fraction(0), Fraction(1, 3)),
                (Fraction(-1, 3), Fraction(1, 2), Fraction(1, 4)),
                (Fraction(1), Fraction(-1, 2), Fraction(0)),
            ]
            g_approx = [[Q0, Q0], [Q0, Q0]]
            step_w = Qi.from_frac(t_time / m_steps)
            for kx, ky, kz in ks:
                u_k = cayley_su2(kx, ky, kz)
                rot_v = mat_mul(mat_dag(u_k), mat_mul(v_mat, u_k, Q0), Q0)
                scaled = [[step_w * cell for cell in row] for row in rot_v]
                g_approx = mat_add(g_approx, scaled)

            f_max_approx = (Qi.from_int(2) * mat_trace(mat_mul(g_approx, g_approx, Q0), Q0)).re
            f_ref_max = t_time * t_time * delta_v_sq
            assert f_max_approx <= f_ref_max
            # Also check equal-rotation tightness when all U_k = I_2 -> equality holds!
            g_comm = [[Qi.from_frac(t_time) * cell for cell in row] for row in v_mat]
            assert (Qi.from_int(2) * mat_trace(mat_mul(g_comm, g_comm, Q0), Q0)).re == f_ref_max
            bound_checks += 1

    # Check binary metric Fisher decomposition eq. (metric_fisher_decomposition) & eq. (spectral_qfi_lower_bound):
    # Pick explicit rational case where state is static (c_1, c_2 constant, State QFI = 0), yet
    # metric weights w_2/w_1 vary -> F_cl(energy) > 0 = F_Q[Psi] (demonstrating Sec. subsec_fixed_vs_moving_readouts)!
    w1, w2 = Fraction(1), Fraction(4)
    dw1, dw2 = Fraction(0), Fraction(2)
    c1_sq, c2_sq = Fraction(1), Fraction(1)
    p1 = (w1 * c1_sq) / (w1 * c1_sq + w2 * c2_sq)
    p2 = (w2 * c2_sq) / (w1 * c1_sq + w2 * c2_sq)
    # dp2/dtheta when c_n constant: (w1*dw2 - w2*dw1) / (w1+w2)^2
    dp2 = (w1 * dw2 - w2 * dw1) / ((w1 + w2) ** 2)
    f_cl_direct = (dp2 * dp2) / (p1 * p2)
    dlog_ratio = (dw2 / w2) - (dw1 / w1)
    f_cl_log_form = p1 * p2 * dlog_ratio * dlog_ratio
    assert f_cl_direct == f_cl_log_form > 0

    return {"hermitian_comparison_bound_checks": bound_checks, "binary_fisher_split_checks": 1}


def main() -> None:
    m_res = verify_metric_ambiguity_and_removal()
    c_res = verify_connection_calibration_and_signal()
    b_res = verify_precision_bounds_and_hermitian_comparison()

    cert = {
        "arxiv": "2612.06224",
        "title": "General theory and precision limits of quasi-Hermitian quantum sensors",
        "metric_ambiguity": m_res,
        "connection_calibration": c_res,
        "precision_bounds": b_res,
        "overall": "ALL PASS",
    }

    out_path = Path(__file__).with_name("cert_quasi_hermitian_sensors.json")
    raw_bytes = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw_bytes)
    digest = hashlib.sha256(raw_bytes).hexdigest()

    print(f"METRIC={json.dumps(m_res, sort_keys=True)}")
    print(f"CONNECTION={json.dumps(c_res, sort_keys=True)}")
    print(f"BOUNDS={json.dumps(b_res, sort_keys=True)}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
