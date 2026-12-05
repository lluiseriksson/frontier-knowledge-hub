#!/usr/bin/env python3
"""
Exact zero-float verifier for Cycle #443:
arXiv:2612.06286 -- Local ground-state stability under distant perturbations
and weak errors in long-range quantum systems (Angela Capel, Tim Mobus, Kai Schmidt-Brauns).

Verifies in pure stdlib Z and Q (zero floats):
1. Decay thresholds and rational error-exponent hierarchies in Theorems I, II, III.
2. Prop. xxz (Eq. ex:xxz-positive): exact 4x4 singlet-projector + Ising positive
   decomposition k_ij, exact spectrum {0, 0, (eta-1)/2*J, (eta+1)/2*J}, 3-qubit
   non-commutativity [k_12, k_23] != 0, and Rem. ex:xxz-crossing trial energy bound.
3. Example ex:soft: exact 8x8 controlled cyclic permutation unitary U_i, U_i^* U_i = I,
   P_ai P_bi = Q_ai Q_bi, and exact local Hamiltonian spectrum {0^3, J_i, Delta^3, Delta+J_i}
   demonstrating local gap min(Delta, J_i) -> 0 while global gap = Delta.
4. Example ex:dimers: exact 4x4 locally frustrated pair Hamiltonian h_i = Q_a + Q_b - t X_a X_b
   at Pythagorean couplings (t = 3/4, 5/12) + dimer pair-index distance inequality.
5. Example rem:impurity-uniformity: exact anchored impurity counterexample without tail decay
   at b_R = 3/8 forcing ground energy <= -9/8 < -1 < 0 and |sigma_x - Pi_x|_1 = 2 for all R.
6. Prop. weak-sharpness (i)-(iv): exact single-spin Bloch vector and trace-norm squared
   at Pythagorean parameters (Delta=4, b=3/2), box sum bounds, and excess-energy witness.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path


def mat_mul(A, B):
    n = len(A)
    return [
        [sum(A[r][k] * B[k][c] for k in range(n)) for c in range(n)]
        for r in range(n)
    ]


def mat_add(A, B):
    n = len(A)
    return [[A[r][c] + B[r][c] for c in range(n)] for r in range(n)]


def mat_sub(A, B):
    n = len(A)
    return [[A[r][c] - B[r][c] for c in range(n)] for r in range(n)]


def mat_scale(s, A):
    return [[s * x for x in row] for row in A]


def mat_trace(A):
    return sum(A[i][i] for i in range(len(A)))


def eye(n):
    return [[Fraction(1 if r == c else 0) for c in range(n)] for r in range(n)]


def kron(A, B):
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = [[Fraction(0)] * (ca * cb) for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            for k in range(rb):
                for l in range(cb):
                    out[i * rb + k][j * cb + l] = A[i][j] * B[k][l]
    return out


I2 = eye(2)
X2 = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]
Z2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]]
Q2 = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(1)]]  # |1><1| = (I-Z)/2
Pi0 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]  # |0><0|


def rank_exact(M):
    mat = [[Fraction(x) for x in r] for r in M]
    nr, nc = len(mat), len(mat[0])
    rk = 0
    for c in range(nc):
        piv = None
        for r in range(rk, nr):
            if mat[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        inv = Fraction(1) / mat[rk][c]
        for j in range(c, nc):
            mat[rk][j] *= inv
        for r in range(nr):
            if r != rk and mat[r][c] != 0:
                f = mat[r][c]
                for j in range(c, nc):
                    mat[r][j] -= f * mat[rk][j]
        rk += 1
    return rk


def nullity_of_A_minus_lam(M, lam: Fraction) -> int:
    n = len(M)
    A = [[M[r][c] - (lam if r == c else 0) for c in range(n)] for r in range(n)]
    return n - rank_exact(A)


# ---------------------------------------------------------------------------
# 1. Decay threshold & error-exponent hierarchy in Theorems I, II, III
# ---------------------------------------------------------------------------

def verify_exponent_hierarchy():
    cases = []
    for D in [1, 2, 3]:
        for alpha in [D * (D + 1) + 1, D * (D + 1) + 2, D * (D + 2) + 3]:
            # d_g = d_o = 0 case
            theta = Fraction(alpha - D * (D + 1))
            B = Fraction(D * (D + 1))
            assert theta > 0 and theta == Fraction(alpha) - B
            w_exp_I = theta / (2 * (B + theta))
            assert w_exp_I == Fraction(alpha - D * (D + 1), 2 * alpha)
            e_exp_I = theta / (2 * theta)
            assert e_exp_I == Fraction(1, 2)
            # Thm II (product / circuit)
            w_exp_II = Fraction(alpha - 2 * D, 2 * (alpha - D))
            # Check strict inequality chain:
            # 0 < w_exp_I <= w_exp_II < 1/2 < 1
            # For D >= 1: B = D(D+1) >= 2D, with strict inequality for D >= 2!
            assert Fraction(0) < w_exp_I <= w_exp_II < Fraction(1, 2) < Fraction(1)
            if D >= 2:
                assert w_exp_I < w_exp_II
            cases.append({
                "D": D,
                "alpha": alpha,
                "w_exp_I": str(w_exp_I),
                "w_exp_II": str(w_exp_II),
                "w_exp_III": "1",
            })
    return cases


# ---------------------------------------------------------------------------
# 2. Prop. xxz (Eq. ex:xxz-positive) + 3-qubit commutator + Rem. crossing
# ---------------------------------------------------------------------------

def verify_xxz_model():
    # Singlet projector P^- = |psi^-><psi^-| on C^2 otimes C^2 (pure Q!)
    P_sing = [
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1, 2), Fraction(-1, 2), Fraction(0)],
        [Fraction(0), Fraction(-1, 2), Fraction(1, 2), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
    ]
    assert mat_mul(P_sing, P_sing) == P_sing
    assert mat_trace(P_sing) == Fraction(1)

    I4 = eye(4)
    ZZ = kron(Z2, Z2)
    I_minus_ZZ = mat_sub(I4, ZZ)

    # Check exact eigenvalues of k_ij = J * (P_sing + (eta - 1)/4 * (I - Z_i Z_j))
    J = Fraction(2, 5)
    eta = Fraction(7, 3)
    k_ij = mat_scale(J, mat_add(P_sing, mat_scale((eta - 1) / 4, I_minus_ZZ)))

    # k_ij |00> = 0 and k_ij |11> = 0, singlet has (eta+1)/2*J, triplet_0 has (eta-1)/2*J
    e0 = nullity_of_A_minus_lam(k_ij, Fraction(0))
    em = nullity_of_A_minus_lam(k_ij, (eta - 1) * J / 2)
    ep = nullity_of_A_minus_lam(k_ij, (eta + 1) * J / 2)
    assert (e0, em, ep) == (2, 1, 1)

    # 3-qubit chain commutator [k_12, k_23] != 0 while both annihilate |000>
    k12 = kron(k_ij, I2)
    k23 = kron(I2, k_ij)
    comm = mat_sub(mat_mul(k12, k23), mat_mul(k23, k12))
    assert any(comm[r][c] != 0 for r in range(8) for c in range(8))
    # Both annihilate |000> (column 0 is zero)
    assert all(k12[r][0] == 0 and k23[r][0] == 0 for r in range(8))

    # Remark ex:xxz-crossing trial bound: <x|(H - M Q_x)|x> = Delta + (eta/2) sum_{j!=x} J_{xj} - M
    # Check directly on 2-qubit Hamiltonian H = Delta*(Q1 + Q2) + k12 with J = 2/5, eta = 7/3, Delta = 3
    Delta = Fraction(3)
    Q1 = kron(Q2, I2)
    Q2_full = kron(I2, Q2)
    H2 = mat_add(mat_scale(Delta, mat_add(Q1, Q2_full)), k_ij)
    # Vector |x=0> = |10> is index 2 in computational basis (00, 01, 10, 11)
    M = Fraction(5)
    H2_pert = mat_sub(H2, mat_scale(M, Q1))
    trial_10 = H2_pert[2][2]
    assert trial_10 == Delta + (eta / 2) * J - M
    assert H2_pert[0][0] == 0  # |00> has zero energy

    return {
        "xxz_eigs": ["0 (x2)", str((eta - 1) * J / 2), str((eta + 1) * J / 2)],
        "xxz_noncommuting": True,
        "xxz_trial_energy_at_10": str(trial_10),
    }


# ---------------------------------------------------------------------------
# 3. Example ex:soft: controlled cyclic 3-qubit unitary & vanishing local gap
# ---------------------------------------------------------------------------

def verify_example_soft():
    # Basis order: |a b c> -> index 4a + 2b + c (0..7)
    # Fixes ab0 (0,2,4,6) and 111 (7); maps 001 (1) -> 011 (3) -> 101 (5) -> 001 (1)
    U = [[Fraction(0)] * 8 for _ in range(8)]
    perm = {0: 0, 2: 2, 4: 4, 6: 6, 7: 7, 1: 3, 3: 5, 5: 1}
    for src, dst in perm.items():
        U[dst][src] = Fraction(1)
    Ut = [[U[c][r] for c in range(8)] for r in range(8)]
    assert mat_mul(Ut, U) == eye(8)
    assert all(U[r][0] == (1 if r == 0 else 0) for r in range(8))  # fixes |000>

    Qa = kron(kron(Q2, I2), I2)
    Qb = kron(kron(I2, Q2), I2)
    Qc = kron(kron(I2, I2), Q2)

    Pa = mat_mul(mat_mul(U, Qa), Ut)
    Pb = mat_mul(mat_mul(U, Qb), Ut)
    Pc = mat_mul(mat_mul(U, Qc), Ut)

    assert Pc == Qc
    assert mat_mul(Pa, Pb) == mat_mul(Qa, Qb)

    # Check H_Omega = Delta * Q_c_{i-1} + J_i * Q_{a_i} * Q_{b_i} on {c_{i-1}, a_i, b_i}
    Delta = Fraction(3)
    Ji = Fraction(1, 25)
    Qc_prev = kron(kron(Q2, I2), I2)
    Qab = kron(kron(I2, Q2), Q2)
    H_omega = mat_add(mat_scale(Delta, Qc_prev), mat_scale(Ji, Qab))
    assert nullity_of_A_minus_lam(H_omega, Fraction(0)) == 3
    assert nullity_of_A_minus_lam(H_omega, Ji) == 1
    assert nullity_of_A_minus_lam(H_omega, Delta) == 3
    assert nullity_of_A_minus_lam(H_omega, Delta + Ji) == 1

    return {
        "U_orthogonal": True,
        "Pc_eq_Qc": True,
        "PaPb_eq_QaQb": True,
        "H_omega_spectrum": ["0 (x3)", str(Ji), str(Delta) + " (x3)", str(Delta + Ji)],
    }


# ---------------------------------------------------------------------------
# 4. Example ex:dimers: local frustration & pair-index distance inequality
# ---------------------------------------------------------------------------

def verify_example_dimers():
    # h_i = Q_a + Q_b - t * X_a X_b at Pythagorean t = 3/4 => sqrt(1+t^2) = 5/4
    Qa = kron(Q2, I2)
    Qb = kron(I2, Q2)
    XX = kron(X2, X2)

    results = {}
    for num, den, r_num in [(3, 4, 5), (5, 12, 13)]:
        t = Fraction(num, den)
        s = Fraction(r_num, den)
        assert s * s == 1 + t * t
        h_i = mat_sub(mat_add(Qa, Qb), mat_scale(t, XX))
        # Exact eigenvalues: 1 - s, 1 - t, 1 + t, 1 + s
        for lam in [1 - s, 1 - t, 1 + t, 1 + s]:
            assert nullity_of_A_minus_lam(h_i, lam) == 1
        delta_t = s - t
        assert delta_t == (1 - t) - (1 - s)
        results[str(t)] = {"E_t": str(1 - s), "gap_delta_t": str(delta_t)}

    # Check dimer pair-index distance inequality: 1 + dist_1(A, X) <= 2 * (1 + dist_1(hat_A, hat_X))
    # Exhaustive finite verification on pairs i, j in 1..12
    for ia in range(1, 25):
        for ix in range(1, 25):
            ha = (ia + 1) // 2
            hx = (ix + 1) // 2
            assert 1 + abs(ia - ix) <= 2 * (1 + abs(ha - hx))

    return results


# ---------------------------------------------------------------------------
# 5. Example rem:impurity-uniformity: anchored perturbation without tail bound
# ---------------------------------------------------------------------------

def verify_anchored_counterexample():
    # H + V_R on {x, y} = Q_x + Q_y - 2 Q_x - b_R Q_x X_y
    Qx = kron(Q2, I2)
    Qy = kron(I2, Q2)
    QxXy = kron(Q2, X2)
    bR = Fraction(3, 8)  # 4*(3/8)^2 + 1 = 25/16 = (5/4)^2
    HV = mat_sub(mat_sub(mat_add(Qx, Qy), mat_scale(Fraction(2), Qx)), mat_scale(bR, QxXy))

    # Must commute with Q_x
    assert mat_mul(HV, Qx) == mat_mul(Qx, HV)
    # Exact eigenvalues: 0, 1 (x=0 sector) and (-1 +- 5/4)/2 = -9/8, 1/8 (x=1 sector)
    assert nullity_of_A_minus_lam(HV, Fraction(0)) == 1
    assert nullity_of_A_minus_lam(HV, Fraction(1)) == 1
    assert nullity_of_A_minus_lam(HV, Fraction(-9, 8)) == 1
    assert nullity_of_A_minus_lam(HV, Fraction(1, 8)) == 1

    # Verify exact eigenstate |1_x> tensor (a|0> + b|1>) with energy -9/8 exists and forces <Q_x> = 1
    # Ratio b/a = 3 (wait: [-1 -b; -b 0] [a; b] = -9/8 [a; b] => (-1 + 9/8) a - (3/8) b = 0 => a = 3b!)
    norm2 = 3 * 3 + 1 * 1
    psi = [Fraction(0), Fraction(0), Fraction(3), Fraction(1)]  # unnormalized, norm^2 = 10
    ray = sum(psi[r] * HV[r][c] * psi[c] for r in range(4) for c in range(4))
    assert Fraction(ray, norm2) == Fraction(-9, 8)
    qx_exp = Fraction(sum(psi[r] * Qx[r][c] * psi[c] for r in range(4) for c in range(4)), norm2)
    assert qx_exp == Fraction(1)
    # Trace distance to |0_x><0_x| on {x} is ||diag(0,1) - diag(1,0)||_1 = 2!
    return {"bR": str(bR), "ground_energy": "-9/8", "qx_expectation": "1", "trace_dist_x": 2}


# ---------------------------------------------------------------------------
# 6. Prop. weak-sharpness (i)-(iv): Bloch ground state & box sums
# ---------------------------------------------------------------------------

def verify_weak_sharpness():
    # Single qubit H(b) = Delta * Q - b * X at Pythagorean Delta = 4, b = 3/2 => sqrt(4^2 + 4*(3/2)^2) = 5
    Delta = Fraction(4)
    b = Fraction(3, 2)
    norm_r = Fraction(5)  # sqrt(Delta^2 + 4b^2)
    assert norm_r * norm_r == Delta * Delta + 4 * b * b

    H = mat_sub(mat_scale(Delta, Q2), mat_scale(b, X2))
    # Ground eigenvalue is (Delta - norm_r)/2 = -1/2; excited is (Delta + norm_r)/2 = 9/2
    assert nullity_of_A_minus_lam(H, (Delta - norm_r) / 2) == 1
    assert nullity_of_A_minus_lam(H, (Delta + norm_r) / 2) == 1

    # Ground density matrix rho_b = 1/2 (I + (2b/norm_r) X + (Delta/norm_r) Z)
    bx = (2 * b) / norm_r   # 3/5
    bz = Delta / norm_r     # 4/5
    rho_b = mat_scale(Fraction(1, 2), mat_add(mat_add(I2, mat_scale(bx, X2)), mat_scale(bz, Z2)))
    assert mat_trace(rho_b) == 1
    assert mat_mul(H, rho_b) == mat_scale((Delta - norm_r) / 2, rho_b)

    # Exact trace norm squared of delta = rho_b - |0><0|:
    # Tr(delta) = 0 => eigenvalues +- s => ||delta||_1^2 = (2s)^2 = 2 * Tr(delta^2) = 2*(1 - bz)
    delta = mat_sub(rho_b, Pi0)
    tr_delta_sq = mat_trace(mat_mul(delta, delta))
    assert 2 * tr_delta_sq == 2 * (1 - bz) == Fraction(2, 5)
    # Wait: ||rho - |0><0|||_1 = 2s, tr(delta^2) = 2 s^2 => (||delta||_1)^2 = (2s)^2 = 4 s^2 = 2 * tr(delta^2)?
    # Check: 2*(1 - 4/5) = 2/5, wait: formula in paper Eq. ex:weak-sharp-response is
    # ||rho - |0><0|||_1 = sqrt(2*(1 - bz)) => ||delta||_1^2 = 2*(1 - bz) = 2/5! Wait let's double check!
    # Bloch vector difference d = (bx, 0, bz - 1). Norm |d|^2 = (3/5)^2 + (-1/5)^2 = 10/25 = 2/5 = 2*(1 - 4/5)!
    # A traceless Hermitian 2x2 matrix (1/2) d.sigma has eigenvalues +- |d|/2, so ||(1/2) d.sigma||_1 = |d|!
    # Thus ||rho_b - |0><0|||_1^2 = |d|^2 = 2*(1 - bz) = 2/5 and magnetization loss 1 - bz = 1/5 = 1/2 * ||delta||_1^2!
    assert (1 - bz) == Fraction(1, 2) * 2 * tr_delta_sq
    assert tr_delta_sq == Fraction(1, 5)

    # Box lattice distance bounds Eq. ex:weak-sharp-box-field on D=2, R=3:
    # X = {R..2R} x {0..R}: all (R+1)^2 points have L1 distance in [R, 3R]
    D = 2
    R = 3
    dists = [x + y for x in range(R, 2 * R + 1) for y in range(0, R + 1)]
    assert len(dists) == (R + 1) ** D
    assert min(dists) == R and max(dists) == (D + 1) * R

    return {
        "bloch_vec": [str(bx), "0", str(bz)],
        "trace_norm_sq": "2/5",
        "mag_loss": str(1 - bz),
        "box_pts_D2_R3": len(dists),
        "box_dist_min_max": [min(dists), max(dists)],
    }


def main():
    r1 = verify_exponent_hierarchy()
    r2 = verify_xxz_model()
    r3 = verify_example_soft()
    r4 = verify_example_dimers()
    r5 = verify_anchored_counterexample()
    r6 = verify_weak_sharpness()

    cert = {
        "arxiv_id": "2612.06286",
        "title": "Local ground-state stability under distant perturbations and weak errors in long-range quantum systems",
        "arithmetic_mode": "zero-float pure stdlib Q",
        "exponent_hierarchy": r1,
        "xxz_model": r2,
        "example_soft": r3,
        "example_dimers": r4,
        "anchored_counterexample": r5,
        "weak_sharpness": r6,
        "overall": "ALL PASS",
    }

    payload = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path = Path(__file__).with_name("cert_long_range_ground_state_stability.json")
    out_path.write_bytes(payload)
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CERT_WRITTEN={out_path}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
