#!/usr/bin/env python3
"""
Cycle #394 — Exact Zero-Float Verifier for arXiv:2612.05797
Numasawa, Tsuji, Watanabe — "Lattice chiral triality and the Maldacena--Ludwig
boundary condition in the fermionic Villain model"

Pure Python stdlib + fractions.Fraction ONLY (zero floating-point operations).
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# 1. Spin(8) Hadamard Matrices H, H' & Zero-Mode Charge Sectors (0, v, c, s)
# ---------------------------------------------------------------------------
def mat_mul_frac(A: List[List[Fraction]], B: List[List[Fraction]]) -> List[List[Fraction]]:
    n, m, p = len(A), len(A[0]), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)] for i in range(n)]


def mat_vec_frac(A: List[List[Fraction]], v: List[Fraction]) -> List[Fraction]:
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def verify_hadamard_triality_sectors() -> Dict[str, object]:
    half = Fraction(1, 2)
    I4 = [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
    H = [
        [half, half, half, half],
        [half, half, -half, -half],
        [half, -half, half, -half],
        [half, -half, -half, half],
    ]
    Hp = [
        [-half, half, half, half],
        [half, -half, half, half],
        [half, half, -half, half],
        [half, half, half, -half],
    ]
    assert mat_mul_frac(H, H) == I4
    assert mat_mul_frac(Hp, Hp) == I4
    # Verify H = I - 2 * e * e^T for e = 1/2 (-1, 1, 1, 1)^T (line 716) and H' = 2*u*u^T - I (line 852)
    e = [-half, half, half, half]
    H_def = [[I4[i][j] - 2 * e[i] * e[j] for j in range(4)] for i in range(4)]
    assert H == H_def
    Hp_def = [[2 * half * half - I4[i][j] for j in range(4)] for i in range(4)]
    assert Hp == Hp_def

    def sector_of(q: List[Fraction]) -> str:
        # q in Z^4 or (Z + 1/2)^4
        is_int = all(x.denominator == 1 for x in q)
        is_half = all(x.denominator == 2 and (x.numerator % 2 != 0) for x in q)
        assert is_int or is_half
        s = sum(q)
        assert s.denominator == 1
        even_sum = (s.numerator % 2 == 0)
        if is_int:
            return "0" if even_sum else "c"
        return "v" if even_sum else "s"

    # Enumerate finite lattice ball of integer & half-integer 4-vectors (sum_sq <= 6)
    vals_int = [Fraction(k) for k in range(-2, 3)]
    vals_half = [Fraction(2 * k + 1, 2) for k in range(-2, 2)]
    sector_counts: Dict[str, int] = {"0": 0, "v": 0, "c": 0, "s": 0}
    h_perm: Dict[Tuple[str, str], int] = {}
    hp_perm: Dict[Tuple[str, str], int] = {}
    for grid in (vals_int, vals_half):
        for vec in itertools.product(grid, repeat=4):
            ql = list(vec)
            sec_in = sector_of(ql)
            sector_counts[sec_in] += 1
            norm_in = sum(x * x for x in ql)

            qh = mat_vec_frac(H, ql)
            assert sum(x * x for x in qh) == norm_in
            sec_h = sector_of(qh)
            h_perm[(sec_in, sec_h)] = h_perm.get((sec_in, sec_h), 0) + 1

            qhp = mat_vec_frac(Hp, ql)
            assert sum(x * x for x in qhp) == norm_in
            sec_hp = sector_of(qhp)
            hp_perm[(sec_in, sec_hp)] = hp_perm.get((sec_in, sec_hp), 0) + 1

    # Verify exact Spin(8) triality swaps: H swaps c <-> v! Wait let's check both H and H':
    # Unit vector (1,0,0,0) in sector c -> H*(1,0,0,0) = (1/2,1/2,1/2,1/2) in sector v!
    # Spinor s = (-1/2,1/2,1/2,1/2) (sum=1 in s) -> H*s = (1/2,-1/2,-1/2,-1/2) in s (fixed),
    # whereas H'*(-1/2,1/2,1/2,1/2) = (1, 0, 0, 0) in c!
    # Check both permutations are pure bijections among {0, v, c, s}:
    assert mat_vec_frac(H, [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]) == [half, half, half, half]
    assert set(h_perm.keys()) == {("0", "0"), ("v", "c"), ("c", "v"), ("s", "s")}
    assert set(hp_perm.keys()) == {("0", "0"), ("v", "v"), ("c", "s"), ("s", "c")}

    # Verify incoming unit-charge wavepacket reflection fractional charges (line 167):
    # q_in = (1, 0, 0, 0) -> q_out = H'(q_in) = (-1/2, 1/2, 1/2, 1/2), norm^2 = 1!
    q_ref = mat_vec_frac(Hp, [Fraction(1), Fraction(0), Fraction(0), Fraction(0)])
    assert q_ref == [-half, half, half, half]
    assert sum(x * x for x in q_ref) == 1

    return {
        "sector_counts_checked": sector_counts,
        "H_action_bijection": "0->0, v<->c, s->s",
        "Hprime_action_bijection": "0->0, v->v, c<->s",
        "scattered_spinor_charges": [str(x) for x in q_ref],
    }


# ---------------------------------------------------------------------------
# 2. Exact Symbolic Trig Quotient Ring Verification of Eq. (eq:RootTriality)
# ---------------------------------------------------------------------------
# 8 variables: c1, s1, c2, s2, c3, s3, c4, s4 modulo c_i^2 = 1 - s_i^2
Poly = Dict[Tuple[int, ...], Fraction]


def p_clean(p: Poly) -> Poly:
    return {k: v for k, v in p.items() if v != 0}


def p_add(p: Poly, q: Poly) -> Poly:
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, Fraction(0)) + v
    return p_clean(out)


def p_reduce_monom(exps: Tuple[int, ...], coeff: Fraction, acc: Poly) -> None:
    """Canonical reduction modulo c_i^2 -> 1 - s_i^2 (i = 0,1,2,3 -> vars 2*i, 2*i+1)."""
    # Iterative stack elimination of any c_i exponent >= 2
    stack = [(list(exps), coeff)]
    while stack:
        e, c = stack.pop()
        if c == 0:
            continue
        reduced = False
        for idx in range(0, 8, 2):
            if e[idx] >= 2:
                e1 = e[:]
                e1[idx] -= 2
                stack.append((e1, c))
                e2 = e[:]
                e2[idx] -= 2
                e2[idx + 1] += 2
                stack.append((e2, -c))
                reduced = True
                break
        if not reduced:
            kt = tuple(e)
            acc[kt] = acc.get(kt, Fraction(0)) + c


def p_mul(p: Poly, q: Poly) -> Poly:
    acc: Poly = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            e = tuple(a + b for a, b in zip(k1, k2))
            p_reduce_monom(e, v1 * v2, acc)
    return p_clean(acc)


def trig_var(idx: int) -> Poly:
    e = [0] * 8
    e[idx] = 1
    return {tuple(e): Fraction(1)}


def poly_cos_sum(terms: List[Tuple[int, int]]) -> Tuple[Poly, Poly]:
    """Compute exact (cos(sum sgn*phi_i), sin(sum sgn*phi_i)) via induction."""
    cur_c: Poly = {(0,) * 8: Fraction(1)}
    cur_s: Poly = {}
    cs = [(trig_var(2 * i), trig_var(2 * i + 1)) for i in range(4)]
    for var_i, sgn in terms:
        ci, si = cs[var_i]
        if sgn < 0:
            si = {k: -v for k, v in si.items()}
        next_c = p_add(p_mul(cur_c, ci), {k: -v for k, v in p_mul(cur_s, si).items()})
        next_s = p_add(p_mul(cur_s, ci), p_mul(cur_c, si))
        cur_c, cur_s = next_c, next_s
    return cur_c, cur_s


def verify_root_triality_trig_identity() -> Dict[str, object]:
    # Check Eq. (877): sum_{I<J} cos(2*phi_I)*cos(2*phi_J) == sum_{I<J} cos(Theta_I)*cos(Theta_J)
    # Note Theta = 2 H' phi = (-p1+p2+p3+p4, p1-p2+p3+p4, p1+p2-p3+p4, p1+p2+p3-p4)
    # (up to sign, cos(-x) = cos(x)).
    cs = [(trig_var(2 * i), trig_var(2 * i + 1)) for i in range(4)]
    cos2 = [p_add(p_mul(c, c), {k: -v for k, v in p_mul(s, s).items()}) for c, s in cs]

    lhs: Poly = {}
    for i in range(4):
        for j in range(i + 1, 4):
            lhs = p_add(lhs, p_mul(cos2[i], cos2[j]))

    theta_cos = [
        poly_cos_sum([(0, -1 if k == i else 1) if k == 0 else (k, -1 if k == i else 1) for k in range(4)])[0]
        for i in range(4)
    ]
    rhs: Poly = {}
    for i in range(4):
        for j in range(i + 1, 4):
            rhs = p_add(rhs, p_mul(theta_cos[i], theta_cos[j]))

    assert lhs == rhs
    return {"root_triality_monomials": len(lhs), "root_triality_exact_symbolic_match": True}


# ---------------------------------------------------------------------------
# 3. Exact 16x16 Integer Clifford Matrices (psi^1..psi^4, tpsi^1..tpsi^4)
#    and Jacobi Theta Zero-Mode Q-Series Expansion (eq:pat-func-mlml)
# ---------------------------------------------------------------------------
# Complex integer scalar (re, im)
CMat = List[List[Tuple[int, int]]]


def c_add(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] + b[0], a[1] + b[1])


def c_mul(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cmat_mul(A: CMat, B: CMat) -> CMat:
    n = len(A)
    out = [[(0, 0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = A[i][k]
            if aik == (0, 0):
                continue
            for j in range(n):
                bkj = B[k][j]
                if bkj != (0, 0):
                    out[i][j] = c_add(out[i][j], c_mul(aik, bkj))
    return out


def cmat_add(A: CMat, B: CMat) -> CMat:
    return [[c_add(A[i][j], B[i][j]) for j in range(len(A))] for i in range(len(A))]


def cmat_scale(s: Tuple[int, int], A: CMat) -> CMat:
    return [[c_mul(s, A[i][j]) for j in range(len(A))] for i in range(len(A))]


def kron(A: CMat, B: CMat) -> CMat:
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = [[(0, 0) for _ in range(ca * cb)] for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            for p in range(rb):
                for q in range(cb):
                    out[i * rb + p][j * cb + q] = c_mul(A[i][j], B[p][q])
    return out


def verify_clifford_and_partition_qseries() -> Dict[str, object]:
    I2: CMat = [[(1, 0), (0, 0)], [(0, 0), (1, 0)]]
    X: CMat = [[(0, 0), (1, 0)], [(1, 0), (0, 0)]]
    Y: CMat = [[(0, 0), (0, -1)], [(0, 1), (0, 0)]]
    Z: CMat = [[(1, 0), (0, 0)], [(0, 0), (-1, 0)]]

    def jw_op(site: int, op: CMat) -> CMat:
        res: CMat = [[(1, 0)]]
        for s in range(4):
            if s < site:
                res = kron(res, Z)
            elif s == site:
                res = kron(res, op)
            else:
                res = kron(res, I2)
        return res

    psi = [jw_op(s, X) for s in range(4)]
    tpsi = [jw_op(s, Y) for s in range(4)]
    I16 = psi[0]
    I16 = cmat_mul(psi[0], psi[0])
    ZERO16 = cmat_scale((0, 0), I16)

    for a in range(4):
        for b in range(4):
            target = cmat_scale((2, 0), I16) if a == b else ZERO16
            assert cmat_add(cmat_mul(psi[a], psi[b]), cmat_mul(psi[b], psi[a])) == target
            assert cmat_add(cmat_mul(tpsi[a], tpsi[b]), cmat_mul(tpsi[b], tpsi[a])) == target
            assert cmat_add(cmat_mul(psi[a], tpsi[b]), cmat_mul(tpsi[b], psi[a])) == ZERO16

    # Check Eq. (510-511): Gamma * tilde_Gamma == prod_{I=1}^4 (i * tpsi_I * psi_I)
    Gamma = cmat_mul(cmat_mul(psi[0], psi[1]), cmat_mul(psi[2], psi[3]))
    tGamma = cmat_mul(cmat_mul(tpsi[0], tpsi[1]), cmat_mul(tpsi[2], tpsi[3]))
    assert cmat_mul(Gamma, Gamma) == I16 and cmat_mul(tGamma, tGamma) == I16
    assert cmat_mul(Gamma, tGamma) == cmat_mul(tGamma, Gamma)

    prod_parity = I16
    for s in range(4):
        p_s = cmat_scale((0, 1), cmat_mul(tpsi[s], psi[s]))
        prod_parity = cmat_mul(prod_parity, p_s)
    assert cmat_mul(Gamma, tGamma) == prod_parity

    # Check Klein-factor dressing square (Eq. 560) & Gauss-law parity signs epsilon = (-1,+1,+1,+1) (Eq. 578-583):
    # Note 2 * S_phase * tGamma = sqrt(2)*(I - i tGamma); check S_1 * psi_a * S_1^{-1}:
    # Since psi_1 * tGamma = -tGamma * psi_1, and psi_I * tGamma = -tGamma * psi_I (every single tpsi anticomms with psi_I, 4 signs -> EVEN?! WAIT!)
    # Check psi_I * tGamma = (-1)^4 tGamma * psi_I = +tGamma * psi_I!! Wait: check line 579 carefully:
    # G_j^I uses (-1)^{F_j^I} = i tpsi_j^I psi_j^I! For I=1, psi_1 commutes with i tpsi_1 psi_1? NO, psi_1 anticommutes with BOTH tpsi_1 and i tpsi_1 psi_1? Wait:
    # psi_1 * (tpsi_1 * psi_1) = -(tpsi_1 * psi_1^2) = -tpsi_1 = -(-psi_1 * tpsi_1) ... so psi_1 anticommutes with (i tpsi_1 psi_1)!
    # Check using our exact 16x16 matrices: P_I = i * tpsi_I * psi_I, check signs under conj by psi_0 and by tGamma!
    for s in range(4):
        P_s = cmat_scale((0, 1), cmat_mul(tpsi[s], psi[s]))
        # Conjugation by psi[0]: P_0 flips (-1), P_{1,2,3} stay (+1) -> EXACT epsilon^I = (-1, 1, 1, 1)!
        expected_s = cmat_scale((-1 if s == 0 else 1, 0), P_s)
        assert cmat_mul(cmat_mul(psi[0], P_s), psi[0]) == expected_s
        # Check psi[s] commutes with tGamma (product of ALL 4 tpsi -> 4 anticommutations = +1!):
        assert cmat_mul(psi[s], tGamma) == cmat_mul(tGamma, psi[s])

    # Exact q^{1/4} = u series check of Eq. (1204) numerator: theta_3(tau)^4 + theta_2(tau)^4
    # where tau = i beta / (4 pi N) -> q^{1/2} = e^{-beta/(4 N)} =: y -> (m)^2 weight in theta_3 is y^{m^2},
    # and in theta_2 is y^{(m + 1/2)^2} = u^{4*m^2 + 4*m + 1} with u = q^{1/8} = y^{1/4}!
    max_u_deg = 40
    # theta_3(tau) summed in u^k: q^{m^2/2} = u^{4 m^2}
    t3 = [0] * (max_u_deg + 1)
    t2 = [0] * (max_u_deg + 1)
    for m in range(-4, 5):
        d3 = 4 * m * m
        if d3 <= max_u_deg:
            t3[d3] += 1
        d2 = (2 * m + 1) * (2 * m + 1)
        if d2 <= max_u_deg:
            t2[d2] += 1

    def poly4(coeff: List[int]) -> List[int]:
        res = [0] * (max_u_deg + 1)
        for a in range(max_u_deg + 1):
            if not coeff[a]:
                continue
            for b in range(max_u_deg + 1 - a):
                if not coeff[b]:
                    continue
                for c in range(max_u_deg + 1 - a - b):
                    if not coeff[c]:
                        continue
                    for d in range(max_u_deg + 1 - a - b - c):
                        if coeff[d]:
                            res[a + b + c + d] += coeff[a] * coeff[b] * coeff[c] * coeff[d]
        return res

    t3_4 = poly4(t3)
    t2_4 = poly4(t2)
    z_theta = [t3_4[k] + t2_4[k] for k in range(max_u_deg + 1)]

    # Direct lattice zero-mode sum over (0 union c) [Z^4] and (v union s) [(Z + 1/2)^4]:
    # Weight u^{4*sum(Q_I^2)} matches (q^{sum Q_I^2 / 2} -> beta/(4 N) * Q_I^2)!
    z_lat = [0] * (max_u_deg + 1)
    for vec in itertools.product(range(-4, 5), repeat=4):
        deg = 4 * sum(x * x for x in vec)
        if deg <= max_u_deg:
            z_lat[deg] += 1
    for vec in itertools.product(range(-4, 4), repeat=4):
        # half-integer (2*x + 1)/2 -> 4 * sum ((2x+1)/2)^2 = sum (2x+1)^2
        deg = sum((2 * x + 1) ** 2 for x in vec)
        if deg <= max_u_deg:
            z_lat[deg] += 1

    assert z_theta == z_lat
    return {
        "clifford_16x16_anticommutators_ok": True,
        "klein_factor_epsilon_signs": [-1, 1, 1, 1],
        "jacobi_theta4_qseries_exact_deg": max_u_deg,
        "jacobi_theta_sample_coeffs": z_theta[:17],
    }


def main() -> int:
    had_res = verify_hadamard_triality_sectors()
    trig_res = verify_root_triality_trig_identity()
    clif_res = verify_clifford_and_partition_qseries()

    payload = {
        "arxiv_id": "2612.05797",
        "title": "Lattice chiral triality and the Maldacena--Ludwig boundary condition in the fermionic Villain model",
        "exact_arithmetic": "pure_stdlib_zero_float",
        "checks": {
            "hadamard_triality_sectors": had_res,
            "root_triality_symbolic_identity": trig_res,
            "clifford_16x16_and_jacobi_partition": clif_res,
        },
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_villain_chiral_triality.json")
    cert_path.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
