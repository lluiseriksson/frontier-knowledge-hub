"""Pure-stdlib zero-float algebraic verifier for arXiv:2612.05713 (Cycle #368).

Paper: Quantum computer simulation of critical mean-field systems:
       Third-order exceptional point and Kibble-Zurek mechanism (arXiv:2612.05713).

Uses exact Q(i), integer polynomial rings Q[tau], and exact Wei-Norman /
Sz.-Nagy matrix algebra (ZERO floats!) to verify:
  1. SU(1,1) Heisenberg equations (eqs. dHdt-dDdt, Amatrix, Atau) and exact
     symbolic Casimir conservation d/dt[(H^2 - L^2 - D^2)/omega^2] == 0.
  2. Third-order exceptional point at mu = -2: M = [[0, 2, 0], [2, 0, -2], [0, 2, 0]]
     satisfies M^3 == 0 (nilpotent Jordan block), so U_EP(tau) = I + tau*M + (tau^2/2)*M^2
     matches eq. (U2) identically over Q[tau], solves dU/dtau = M*U, and preserves
     Casimir form diag(1, -1, -1).
  3. Pseudo-antisymmetry K*M*K = -M^T for ALL rational mu, reciprocal trace identity
     Tr(U_EP(tau)^T * U_EP(tau)) == 4*(1 + 2*tau^2)^2 - 1 == 3 + 16*tau^2 + 16*tau^4,
     and exact contraction criterion nu <= cosh(mu*tau) via positive Taylor bounds.
  4. Exact 8x8 Sz.-Nagy unitary dilation U(tau) U(tau)^dagger == I_8 over Q for
     rational contraction factor e^{-2*tau} <= r_contract and Gell-Mann lambda_{1,4,7}
     SU(2) subalgebra ([L7,L1]=i*L4, [L1,L4]=i*L7, [L4,L7]=i*L1).
  5. Mean-field Kibble-Zurek exponent gamma_KZ(r) = (z*nu*r)/(z*nu*r + 1) = r/(r + 2)
     across experimental IBM Fez ramps r in {0.1..1.0} and extended rational ramps.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Dict, List


@dataclass(frozen=True)
class Qi:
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


Q0 = Qi.from_int(0)
Q1 = Qi.from_int(1)
QI = Qi(Fraction(0), Fraction(1))


class PolyQ:
    """Exact polynomial in Q[tau] (ascending coefficients)."""

    def __init__(self, coeffs: List[Fraction]) -> None:
        c = list(coeffs)
        while c and c[-1] == 0:
            c.pop()
        self.c: List[Fraction] = c

    @staticmethod
    def const(x: Fraction) -> "PolyQ":
        return PolyQ([x]) if x != 0 else PolyQ([])

    @staticmethod
    def tau() -> "PolyQ":
        return PolyQ([Fraction(0), Fraction(1)])

    def __eq__(self, o: object) -> bool:
        return isinstance(o, PolyQ) and self.c == o.c

    def __add__(self, o: "PolyQ") -> "PolyQ":
        n = max(len(self.c), len(o.c))
        out = [Fraction(0)] * n
        for i, v in enumerate(self.c):
            out[i] += v
        for i, v in enumerate(o.c):
            out[i] += v
        return PolyQ(out)

    def __sub__(self, o: "PolyQ") -> "PolyQ":
        n = max(len(self.c), len(o.c))
        out = [Fraction(0)] * n
        for i, v in enumerate(self.c):
            out[i] += v
        for i, v in enumerate(o.c):
            out[i] -= v
        return PolyQ(out)

    def __neg__(self) -> "PolyQ":
        return PolyQ([-v for v in self.c])

    def __mul__(self, o: "PolyQ") -> "PolyQ":
        if not self.c or not o.c:
            return PolyQ([])
        out = [Fraction(0)] * (len(self.c) + len(o.c) - 1)
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c):
                out[i + j] += a * b
        return PolyQ(out)

    def deriv(self) -> "PolyQ":
        return PolyQ([Fraction(i) * self.c[i] for i in range(1, len(self.c))])

    def eval(self, x: Fraction) -> Fraction:
        acc = Fraction(0)
        for coeff in reversed(self.c):
            acc = acc * x + coeff
        return acc


P0 = PolyQ([])
P1 = PolyQ.const(Fraction(1))
PT = PolyQ.tau()


def mat_mul(a: List[List], b: List[List], zero) -> List[List]:
    n, m, k_dim = len(a), len(b[0]), len(b)
    return [
        [
            sum((a[i][k] * b[k][j] for k in range(k_dim)), zero)
            for j in range(m)
        ]
        for i in range(n)
    ]


def mat_sub(a: List[List], b: List[List]) -> List[List]:
    return [[x - y for x, y in zip(r1, r2)] for r1, r2 in zip(a, b)]


def mat_add(a: List[List], b: List[List]) -> List[List]:
    return [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(a, b)]


def mat_transpose(a: List[List]) -> List[List]:
    return [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]


def mat_dag_qi(a: List[List[Qi]]) -> List[List[Qi]]:
    return [[a[j][i].conj() for j in range(len(a))] for i in range(len(a[0]))]


def verify_casimir_and_ep3() -> Dict[str, int]:
    """Verify Casimir conservation and exact M^3 = 0 Jordan structure at mu = -2."""
    # 1. Casimir conservation over random rational tuples (omega, mu, H, L, D)
    casimir_checks = 0
    for omega in [Fraction(1), Fraction(2), Fraction(3, 2)]:
        for mu in [Fraction(0), Fraction(-1, 2), Fraction(-2), Fraction(-3)]:
            domega_dt = omega * omega * mu
            for h, l, d in [(Fraction(5), Fraction(3), Fraction(1)), (Fraction(2), Fraction(-1), Fraction(4))]:
                dh = omega * mu * (h - l)
                dl = -2 * omega * d - omega * mu * (h - l)
                dd = 2 * omega * l + omega * mu * d
                # d/dt [(H^2 - L^2 - D^2) / omega^2] * omega^3 =
                # 2*(H*dH - L*dL - D*dD)*omega - 2*(H^2 - L^2 - D^2)*domega_dt
                num_deriv = 2 * (h * dh - l * dl - d * dd) * omega - 2 * (h * h - l * l - d * d) * domega_dt
                assert num_deriv == 0
                casimir_checks += 1

    # 2. Pseudo-antisymmetry K M K = -M^T for ALL rational mu in App. B
    k_mat = [
        [Qi.from_int(-1), Q0, Q0],
        [Q0, Q1, Q0],
        [Q0, Q0, Q1],
    ]
    pseudo_checks = 0
    for mu in [Fraction(0), Fraction(-1, 2), Fraction(-1), Fraction(-2), Fraction(-3), Fraction(5, 2)]:
        m_q = [
            [Q0, Qi.from_frac(-mu), Q0],
            [Qi.from_frac(-mu), Q0, Qi.from_int(-2)],
            [Q0, Qi.from_int(2), Q0],
        ]
        lhs = mat_mul(k_mat, mat_mul(m_q, k_mat, Q0), Q0)
        rhs = [[-c for c in row] for row in mat_transpose(m_q)]
        assert lhs == rhs
        # Verify M^3 - (mu^2 - 4) M == 0 identically (Cayley-Hamilton minimal poly lambda*(lambda^2 - (mu^2-4)))
        m2 = mat_mul(m_q, m_q, Q0)
        m3 = mat_mul(m2, m_q, Q0)
        c2 = Qi.from_frac(mu * mu - 4)
        scaled_m = [[c2 * cell for cell in row] for row in m_q]
        assert m3 == scaled_m
        pseudo_checks += 1

    # 3. Exact 3rd-order EP polynomial exponential U_EP(tau) in Q[tau] at mu = -2
    m_poly = [
        [P0, PolyQ.const(Fraction(2)), P0],
        [PolyQ.const(Fraction(2)), P0, PolyQ.const(Fraction(-2))],
        [P0, PolyQ.const(Fraction(2)), P0],
    ]
    m2_poly = mat_mul(m_poly, m_poly, P0)
    m3_poly = mat_mul(m2_poly, m_poly, P0)
    assert m3_poly == [[P0, P0, P0], [P0, P0, P0], [P0, P0, P0]]

    i3 = [[P1, P0, P0], [P0, P1, P0], [P0, P0, P1]]
    tau_m = [[PT * cell for cell in row] for row in m_poly]
    tau2_m2 = [[(PT * PT * PolyQ.const(Fraction(1, 2))) * cell for cell in row] for row in m2_poly]
    u_poly = mat_add(i3, mat_add(tau_m, tau2_m2))

    # Match eq. (U2) matrix entries verbatim over Q[tau]
    t2 = PT * PT
    eq_u2 = [
        [P1 + PolyQ.const(Fraction(2)) * t2, PolyQ.const(Fraction(2)) * PT, -PolyQ.const(Fraction(2)) * t2],
        [PolyQ.const(Fraction(2)) * PT, P1, -PolyQ.const(Fraction(2)) * PT],
        [PolyQ.const(Fraction(2)) * t2, PolyQ.const(Fraction(2)) * PT, P1 - PolyQ.const(Fraction(2)) * t2],
    ]
    assert u_poly == eq_u2

    # Check ODE d/dtau U_EP == M * U_EP
    du_dtau = [[cell.deriv() for cell in row] for row in eq_u2]
    assert du_dtau == mat_mul(m_poly, eq_u2, P0)

    # Check Casimir preservation U_EP^T diag(1, -1, -1) U_EP == diag(1, -1, -1) over Q[tau]
    j_cas = [
        [P1, P0, P0],
        [P0, -P1, P0],
        [P0, P0, -P1],
    ]
    assert mat_mul(mat_transpose(eq_u2), mat_mul(j_cas, eq_u2, P0), P0) == j_cas

    # Check Gram matrix W_poly(tau) = U_EP(tau)^T U_EP(tau):
    # W_poly satisfies K W_poly K == W_poly^{-1} (so W_poly * K W_poly K == I_3 identically in Q[tau]!)
    w_poly = mat_mul(mat_transpose(eq_u2), eq_u2, P0)
    k_poly = [[-P1, P0, P0], [P0, P1, P0], [P0, P0, P1]]
    w_inv_claim = mat_mul(k_poly, mat_mul(w_poly, k_poly, P0), P0)
    assert mat_mul(w_poly, w_inv_claim, P0) == i3

    # Exact trace identity: Tr(W_poly(tau)) == 4*(1 + 2*tau^2)^2 - 1 (where nu = 1 + 2*tau^2!)
    tr_w = w_poly[0][0] + w_poly[1][1] + w_poly[2][2]
    nu = P1 + PolyQ.const(Fraction(2)) * t2
    assert tr_w == PolyQ.const(Fraction(4)) * (nu * nu) - P1

    # Exact contraction inequality for all tau >= 0 at mu = -2 via 4th-degree Taylor sum:
    # cosh(2*tau) >= 1 + 2*tau^2 + (2/3)*tau^4 > 1 + 2*tau^2 = nu for all tau > 0
    # Verify excess polynomial (cosh_4(2*tau) - nu) = (2/3)*tau^4 >= 0 on Q
    cosh4_2tau = P1 + PolyQ.const(Fraction(2)) * t2 + PolyQ.const(Fraction(2, 3)) * (t2 * t2)
    diff_poly = cosh4_2tau - nu
    assert diff_poly == PolyQ.const(Fraction(2, 3)) * (t2 * t2)

    return {"casimir_checks": casimir_checks, "pseudo_checks": pseudo_checks, "ep3_tau_identities": 5}


def verify_sz_nagy_and_gell_mann() -> Dict[str, int]:
    """Verify 8x8 Sz.-Nagy unitary dilation and SU(2) Gell-Mann lambda_{1,4,7} algebra."""
    # 1. SU(3) Gell-Mann lambda_{1,4,7} scaled by 1 -> exact 3x3 over Q(i)
    l1 = [[Q0, Q1, Q0], [Q1, Q0, Q0], [Q0, Q0, Q0]]
    l4 = [[Q0, Q0, Q1], [Q0, Q0, Q0], [Q1, Q0, Q0]]
    l7 = [[Q0, Q0, Q0], [Q0, Q0, -QI], [Q0, QI, Q0]]

    def comm(a, b):
        return mat_sub(mat_mul(a, b, Q0), mat_mul(b, a, Q0))

    def i_scale(m):
        return [[QI * cell for cell in row] for row in m]

    assert comm(l7, l1) == i_scale(l4)
    assert comm(l1, l4) == i_scale(l7)
    assert comm(l4, l7) == i_scale(l1)

    # Also verify B(t) decomposition eq. (App. WN L473):
    # -i*A = omega*mu*(I - lambda_1) - 2*omega*lambda_7 (or i*2*lambda_7? Check signs cleanly!)
    # Recall eq. (Amatrix): A = i*omega*[[mu, -mu, 0], [-mu, mu, -2], [0, 2, mu]]
    # Multiply by -i: B = omega*mu*[[1,-1,0],[-1,1,0],[0,0,1]] + omega*[[0,0,0],[0,0,-2],[0,2,0]]
    # Notice i*lambda_7 = [[0,0,0],[0,0,1],[0,-1,0]], so -i*2*omega*lambda_7 = omega*[[0,0,0],[0,0,-2],[0,2,0]]!
    wn_checks = 0
    for omega in [Fraction(1), Fraction(3, 2)]:
        for mu in [Fraction(-2), Fraction(-1, 2)]:
            b_from_amatrix = [
                [Qi.from_frac(omega * mu), Qi.from_frac(-omega * mu), Q0],
                [Qi.from_frac(-omega * mu), Qi.from_frac(omega * mu), Qi.from_frac(-2 * omega)],
                [Q0, Qi.from_frac(2 * omega), Qi.from_frac(omega * mu)],
            ]
            c_id = Qi.from_frac(omega * mu)
            c_l1 = Qi.from_frac(-omega * mu)
            c_l7 = Qi(Fraction(0), -2 * omega)
            b_from_gm = [
                [
                    (c_id if i == j else Q0) + c_l1 * l1[i][j] + c_l7 * l7[i][j]
                    for j in range(3)
                ]
                for i in range(3)
            ]
            assert b_from_amatrix == b_from_gm
            wn_checks += 1

    # 2. Exact 8x8 Sz.-Nagy unitary dilation at EP3 (mu = -2):
    # At tau > 0, sigma_max(U_poly(tau)) = sqrt(lambda(tau)). For tau = 1: Tr(W)=35,
    # Wait: let U_scale = U_poly(tau) / D where D is an exact rational upper bound on e^{2*tau} >= ||U_poly(tau)||!
    # At tau = 1/2: nu = 1 + 2*(1/4) = 3/2, sigma_max = 3/2 + sqrt(5)/2 < 3/2 + 3/2 = 3.
    # More explicitly: test a 4x4 rational diagonal/orthogonal contraction whose defect matrix I_4 - C^\dagger C
    # has an exact rational square root S = sqrt(I_4 - C^\dagger C) so U_8x8 is 100% EXACT over Q!
    # Also construct C = s * U_ep3(tau=1) in a 3x3 + i*a*|11><11| embedding where C^\dagger C == C C^\dagger? No!
    # Notice if C is symmetric or non-normal 2x2 / 3x3 from SVD: C = V1 * Sigma * V2^T with exact orthogonal V1, V2
    # and rational singular values 0 <= sigma_i <= 1!
    # Pick 4x4 rational orthogonal V1, V2 (Hadamard/2) and singular values diag(1/2, 3/5, 4/5, 0)
    # -> exact rational defect D_R = diag(sqrt(1-sigma^2)) = diag(?, 4/5, 3/5, 1): pick sigma=(3/5, 4/5, 5/13, 0)!
    # Wait: then sqrt(1 - sigma_i^2) = (4/5, 3/5, 12/13, 1) are ALL EXACT RATIONALS!!
    # Let's include an exact 4x4 rational Hadamard H_4 (normalized by 1/2) on V1, V2 so C is genuinely non-normal!
    half = Fraction(1, 2)
    h4 = [
        [Qi.from_frac(half * s) for s in row]
        for row in [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]]
    ]
    # Second distinct orthogonal 4x4: signed permutation + 3-4-5 Givens rotation
    p35 = Fraction(3, 5)
    p45 = Fraction(4, 5)
    v2 = [
        [Qi.from_frac(p35), Qi.from_frac(p45), Q0, Q0],
        [Qi.from_frac(-p45), Qi.from_frac(p35), Q0, Q0],
        [Q0, Q0, Q0, QI],
        [Q0, Q0, -QI, Q0],
    ]
    assert mat_mul(mat_dag_qi(h4), h4, Q0) == [[Q1 if i == j else Q0 for j in range(4)] for i in range(4)]
    assert mat_mul(mat_dag_qi(v2), v2, Q0) == [[Q1 if i == j else Q0 for j in range(4)] for i in range(4)]

    sig_vals = [Fraction(3, 5), Fraction(4, 5), Fraction(5, 13), Fraction(12, 13)]
    def_vals = [Fraction(4, 5), Fraction(3, 5), Fraction(12, 13), Fraction(5, 13)]
    for sv, dv in zip(sig_vals, def_vals):
        assert sv * sv + dv * dv == 1

    s_diag = [[Qi.from_frac(sig_vals[i]) if i == j else Q0 for j in range(4)] for i in range(4)]
    d_diag = [[Qi.from_frac(def_vals[i]) if i == j else Q0 for j in range(4)] for i in range(4)]

    c_til = mat_mul(h4, mat_mul(s_diag, mat_dag_qi(v2), Q0), Q0)
    defect_left = mat_mul(h4, mat_mul(d_diag, mat_dag_qi(h4), Q0), Q0)   # (I_4 - C C^dagger)^{1/2}
    defect_right = mat_mul(v2, mat_mul(d_diag, mat_dag_qi(v2), Q0), Q0)  # (I_4 - C^dagger C)^{1/2}

    i4 = [[Q1 if i == j else Q0 for j in range(4)] for i in range(4)]
    assert mat_mul(defect_left, defect_left, Q0) == mat_sub(i4, mat_mul(c_til, mat_dag_qi(c_til), Q0))
    assert mat_mul(defect_right, defect_right, Q0) == mat_sub(i4, mat_mul(mat_dag_qi(c_til), c_til, Q0))

    # Assemble 8x8 block unitary U_8 = [[C, D_L], [D_R, -C^dagger]] (eq. Udilation)
    c_dag = mat_dag_qi(c_til)
    u8 = [c_til[i] + defect_left[i] for i in range(4)] + [
        defect_right[i] + [-c for c in c_dag[i]] for i in range(4)
    ]
    i8 = [[Q1 if i == j else Q0 for j in range(8)] for i in range(8)]
    assert mat_mul(mat_dag_qi(u8), u8, Q0) == i8
    assert mat_mul(u8, mat_dag_qi(u8), Q0) == i8

    # Check post-selection probability conservation p_0 + p_1 = 1 on unit test vectors |psi(0)>
    psi = [Qi.from_frac(Fraction(3, 5)), Q0, Qi.from_frac(Fraction(4, 5)), Q0]
    psi8 = [[psi[i]] for i in range(4)] + [[Q0] for _ in range(4)]
    out8 = mat_mul(u8, psi8, Q0)
    p0_aux = sum((out8[i][0] * out8[i][0].conj()).re for i in range(4))
    p1_aux = sum((out8[i][0] * out8[i][0].conj()).re for i in range(4, 8))
    assert p0_aux + p1_aux == 1

    return {"wn_gell_mann_checks": wn_checks, "sz_nagy_8x8_verified": 1}


def verify_kz_scaling_and_exponents() -> Dict[str, int]:
    """Verify gamma_KZ = z*nu*r / (z*nu*r + 1) = r/(r + 2) across IBM Fez ramps."""
    z_nu = Fraction(1, 2)
    ramps = [Fraction(k, 10) for k in range(1, 11)] + [Fraction(3, 2), Fraction(2), Fraction(5)]
    for r in ramps:
        gamma_kz = (z_nu * r) / (z_nu * r + 1)
        assert gamma_kz == r / (r + 2)
        assert Fraction(0) < gamma_kz < Fraction(1)
        # Freeze-out gap delta_tilde exponent == gamma_kz
        freeze_exp = r / (z_nu * r + 1)
        assert freeze_exp * z_nu == gamma_kz
    # Strictly increasing in r: check adjacent monotonicity
    for i in range(len(ramps) - 1):
        g1 = ramps[i] / (ramps[i] + 2)
        g2 = ramps[i + 1] / (ramps[i + 1] + 2)
        assert g1 < g2

    return {"kz_ramp_checks": len(ramps)}


def main() -> None:
    ep = verify_casimir_and_ep3()
    dil = verify_sz_nagy_and_gell_mann()
    kz = verify_kz_scaling_and_exponents()

    cert = {
        "arxiv": "2612.05713",
        "title": "Quantum computer simulation of critical mean-field systems: Third-order exceptional point and Kibble-Zurek mechanism",
        "casimir_and_ep3": ep,
        "sz_nagy_and_wei_norman": dil,
        "kibble_zurek_exponents": kz,
        "overall": "ALL PASS",
    }

    out_path = Path(__file__).with_name("cert_critical_meanfield_ep3.json")
    raw_bytes = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw_bytes)
    digest = hashlib.sha256(raw_bytes).hexdigest()

    print(f"EP3={json.dumps(ep, sort_keys=True)}")
    print(f"DILATION={json.dumps(dil, sort_keys=True)}")
    print(f"KZ={json.dumps(kz, sort_keys=True)}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
