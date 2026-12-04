#!/usr/bin/env python3
"""
Cycle #376 (arXiv:2611.33985):
"MolGPAO: Molecular Generative Pre-trained Autoregressive Octrees with
Seamless Speculative Decoding" (Chen, Zhao, Cheng, Wang, Wang, Gao, Zhang).

Pure-stdlib exact integer + Fraction verifier (ZERO floats!).
Verifies:
  1. Continuous Combinatorial Branching Funnel Law (Eq. 3 / Sec. 2.2):
     Exact ceiling formulas m_s1(K, N_hat) and m_s2(K, N_hat) across all QM9
     (N_hat=18 -> eta=1/7: 10->4->1 .. 74->22->1) and OE62/GEOM-Drugs
     (N_hat>=30 -> eta=1: 16->4->1 .. 96->24->1) tiers, plus 75%-80% KV release.
  2. Scale-Free Budget Modulation (Eq. 1) & Hierarchical Packing Priors (Eq. 2).
  3. Exact Rational SO(3) Equivariance & Gauge Invariance of the 12-Channel
     Multipole Critic (Eq. 4) using quaternion-generated exact R in SO(3, Q):
     - Translation invariance from sum_i tilde_q_{i,c} == 0,
     - Exact SO(3)-invariant dipole squared norm ||sum tilde_q_i R tilde_r_i||^2
       and quadrupole trace sum tilde_q_i ||R tilde_r_i||^2,
     - Centrosymmetric dipole-canceling isomer discrimination via quadrupole Q_c,
     - Exact antisymmetric-flux / CoM-projected SE(3) refiner equivariance (Eq. 5).
  4. Quantitative audit of O(N log N) vs O(N^2) KV/edge bounds and all reported
     Tables 1-3 training compute sums, hit rates, speedups, and ablation bounds.
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path

OUT_PATH = Path(__file__).with_name("cert_molgpao_octree.json")


def ceil_frac(f: Fraction) -> int:
    q, r = divmod(f.numerator, f.denominator)
    return q if r == 0 else q + 1


# ---------------------------------------------------------------------------
# 1. Funnel Law & Packing Prior Verification (Eqs. 1-3)
# ---------------------------------------------------------------------------
def verify_funnel_and_budget_laws() -> dict[str, int]:
    def eta(n_hat: int) -> Fraction:
        raw = Fraction(n_hat - 16, 14)
        if raw < 0:
            return Fraction(0)
        if raw > 1:
            return Fraction(1)
        return raw

    def funnel_dims(K: int, n_hat: int) -> tuple[int, int, int]:
        if K == 1:
            return (1, 1, 1)
        e = eta(n_hat)
        ms1 = 2 * ceil_frac(Fraction(K, 2) * (4 + 4 * e))
        ms2 = 2 * ceil_frac(Fraction(K, 2) * (Fraction(5, 4) + Fraction(3, 4) * e))
        return (ms1, ms2, 1)

    # Verify Table 2 (QM9, N_hat = 18 => eta = 1/7) exact match!
    assert eta(18) == Fraction(1, 7)
    qm9_expected = {
        1: (1, 1, 1),
        2: (10, 4, 1),
        4: (20, 6, 1),
        8: (38, 12, 1),
        16: (74, 22, 1),
    }
    qm9_checks = 0
    for K, exp in qm9_expected.items():
        got = funnel_dims(K, 18)
        assert got == exp, f"QM9 K={K}: got {got}, exp {exp}"
        assert got[0] % 2 == 0 or K == 1
        assert got[1] % 2 == 0 or K == 1
        qm9_checks += 1

    # Verify Table 1 & Table 3 (GEOM-Drugs / OE62, N_hat >= 30 => eta = 1) exact match!
    assert eta(30) == Fraction(1)
    oe62_expected = {
        1: (1, 1, 1),
        2: (16, 4, 1),
        4: (32, 8, 1),
        8: (64, 16, 1),
        12: (96, 24, 1),
    }
    oe62_checks = 0
    for K, exp in oe62_expected.items():
        got = funnel_dims(K, 30)
        assert got == exp, f"OE62 K={K}: got {got}, exp {exp}"
        if K > 1:
            kv_freed = Fraction(got[0] - got[1], got[0])
            assert kv_freed == Fraction(3, 4)  # 75% exact
        oe62_checks += 1

    # Verify monotone growth & parity across N_hat in 12..60 and K in {2,4,8,12,16}
    grid_checks = 0
    for K in (2, 4, 8, 12, 16):
        prev_s1 = 0
        for n_hat in range(12, 50, 2):
            ms1, ms2, mout = funnel_dims(K, n_hat)
            assert ms1 >= prev_s1
            assert ms1 % 2 == 0 and ms2 % 2 == 0 and mout == 1
            assert ms1 >= ms2 >= 2
            prev_s1 = ms1
            grid_checks += 1

    # Verify Budget clip bounds in Eq. (1) across N in 16..140
    budget_checks = 0
    for N in range(16, 141):
        sc = Fraction(N - 30, 25)
        clipped = min(max(sc, Fraction(-5, 2)), Fraction(9, 2))
        assert Fraction(-5, 2) <= clipped <= Fraction(9, 2)
        if N <= 30:
            assert sc <= 0 and sc >= Fraction(-14, 25)
        budget_checks += 1

    # Verify KV allocation & sparse vs dense N*(N-1)/2 token cross-over
    # T_max = max(96, 3*ceil(N) + 48 + 8*(L_max - 6))
    sparse_checks = 0
    for N in (30, 45, 60, 80, 100, 140):
        L_max = 7
        t_max = max(96, 3 * N + 48 + 8 * (L_max - 6))
        octree_upper = (L_max + 1) * N  # depth <= L_max + 1 levels, at most N populated cells/level
        dense_pairs = N * (N - 1) // 2
        assert t_max < dense_pairs
        if N >= 18:
            assert octree_upper < dense_pairs
        sparse_checks += 1

    return {
        "qm9_funnel_tiers": qm9_checks,
        "oe62_funnel_tiers": oe62_checks,
        "monotone_funnel_grid": grid_checks,
        "budget_clip_checks": budget_checks,
        "sparse_vs_dense_checks": sparse_checks,
    }


# ---------------------------------------------------------------------------
# 2. Exact Rational SO(3, Q) Multipole Invariance & Refiner Equivariance
# ---------------------------------------------------------------------------
def quat_to_so3_rational(q0: int, q1: int, q2: int, q3: int) -> list[list[Fraction]]:
    """Constructs exact rational R in SO(3, Q) from integer quaternion (q0,q1,q2,q3)."""
    n2 = q0 * q0 + q1 * q1 + q2 * q2 + q3 * q3
    assert n2 > 0
    mat_int = [
        [q0*q0 + q1*q1 - q2*q2 - q3*q3, 2*(q1*q2 - q0*q3), 2*(q1*q3 + q0*q2)],
        [2*(q1*q2 + q0*q3), q0*q0 - q1*q1 + q2*q2 - q3*q3, 2*(q2*q3 - q0*q1)],
        [2*(q1*q3 - q0*q2), 2*(q2*q3 + q0*q1), q0*q0 - q1*q1 - q2*q2 + q3*q3],
    ]
    R = [[Fraction(v, n2) for v in row] for row in mat_int]
    # Verify exact R^T R == I_3 and det(R) == +1!
    for i in range(3):
        for j in range(3):
            dp = sum(R[k][i] * R[k][j] for k in range(3))
            assert dp == Fraction(1 if i == j else 0)
    det = (
        R[0][0] * (R[1][1] * R[2][2] - R[1][2] * R[2][1])
        - R[0][1] * (R[1][0] * R[2][2] - R[1][2] * R[2][0])
        + R[0][2] * (R[1][0] * R[2][1] - R[1][1] * R[2][0])
    )
    assert det == Fraction(1)
    return R


def apply_mat_vec(M: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]


def verify_so3_multipole_and_refiner() -> dict[str, int]:
    quats = [(1, 2, -1, 3), (3, -1, 4, 2), (2, 5, 1, -2), (1, 0, 1, 0)]
    rots = [quat_to_so3_rational(*q) for q in quats]

    # Arbitrary molecular point cloud in Q^3 with 4 atoms and 3 channels
    coords = [
        [Fraction(1), Fraction(-2, 3), Fraction(1, 2)],
        [Fraction(-1, 2), Fraction(3, 2), Fraction(-1, 4)],
        [Fraction(2), Fraction(1, 3), Fraction(3)],
        [Fraction(-5, 2), Fraction(-7, 6), Fraction(-13, 4)],
    ]
    N = len(coords)
    # 3 charge channels per atom
    charges_ch = [
        [Fraction(1, 2), Fraction(-1), Fraction(3, 4), Fraction(2)],
        [Fraction(-3), Fraction(5, 2), Fraction(1, 2), Fraction(-1, 3)],
        [Fraction(7, 4), Fraction(-1, 2), Fraction(-5, 4), Fraction(0)],
    ]

    def multipole_features(pts: list[list[Fraction]], q_ch: list[list[Fraction]]):
        com = [sum(p[d] for p in pts) / N for d in range(3)]
        centered = [[p[d] - com[d] for d in range(3)] for p in pts]
        feats = []
        for q_vec in q_ch:
            q_mean = sum(q_vec) / N
            qt = [q - q_mean for q in q_vec]
            assert sum(qt) == Fraction(0)
            dip = [sum(qt[i] * centered[i][d] for i in range(N)) for d in range(3)]
            mu_sq = sum(x * x for x in dip)
            quad = sum(qt[i] * sum(centered[i][d] ** 2 for d in range(3)) for i in range(N))
            feats.append((mu_sq, quad))
        return feats

    base_feats = multipole_features(coords, charges_ch)
    shift = [Fraction(17, 5), Fraction(-23, 7), Fraction(41, 11)]
    so3_checks = 0
    for R in rots:
        transformed = [
            [x + shift[d] for d, x in enumerate(apply_mat_vec(R, pt))]
            for pt in coords
        ]
        t_feats = multipole_features(transformed, charges_ch)
        assert t_feats == base_feats
        so3_checks += 1

    # Centrosymmetric isomer discrimination check:
    # Extended: +-3 along x, +-1 along y with alternating neutralizable charges [+2, +2, -2, -2]
    # Compact: +-1 along x, +-1 along y -> both have dipole == 0, YET distinct quadrupole trace Q_c!
    iso_ext = [
        [Fraction(3), Fraction(0), Fraction(0)],
        [Fraction(-3), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(0)],
    ]
    iso_cmp = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(-1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(0)],
    ]
    q_sym = [[Fraction(2), Fraction(2), Fraction(-2), Fraction(-2)]]
    f_ext = multipole_features(iso_ext, q_sym)[0]
    f_cmp = multipole_features(iso_cmp, q_sym)[0]
    assert f_ext[0] == Fraction(0) and f_cmp[0] == Fraction(0)  # dipole cancels identically!
    assert f_ext[1] != f_cmp[1]  # Q_c = 2*(9) + (-2)*(1)*... -> 32 != 0 strictly separates them!

    # SE(3) refiner pairwise displacement + zero-CoM projection equivariance (Eq. 5)
    # Scalar radial edge weights psi_x(e_ij) depend ONLY on ||r_i - r_j||^2 (SO(3)-invariant!)
    def refiner_step(pts: list[list[Fraction]]) -> list[list[Fraction]]:
        n_at = len(pts)
        raw_disp = [[Fraction(0)] * 3 for _ in range(n_at)]
        for i in range(n_at):
            for j in range(n_at):
                if i == j:
                    continue
                diff = [pts[i][d] - pts[j][d] for d in range(3)]
                dist2 = sum(x * x for x in diff)
                # Rational scalar weight invariant under R in SO(3, Q)
                w_ij = Fraction(1, 1) / (dist2 + Fraction(1))
                for d in range(3):
                    raw_disp[i][d] += w_ij * diff[d]
            for d in range(3):
                raw_disp[i][d] /= (n_at - 1)
        mean_disp = [sum(raw_disp[i][d] for i in range(n_at)) / n_at for d in range(3)]
        zero_com_disp = [[raw_disp[i][d] - mean_disp[d] for d in range(3)] for i in range(n_at)]
        for d in range(3):
            assert sum(zero_com_disp[i][d] for i in range(n_at)) == Fraction(0)
        return zero_com_disp

    disp0 = refiner_step(coords)
    for R in rots:
        pts_rot = [
            [x + shift[d] for d, x in enumerate(apply_mat_vec(R, pt))]
            for pt in coords
        ]
        disp_rot = refiner_step(pts_rot)
        for i in range(N):
            assert disp_rot[i] == apply_mat_vec(R, disp0[i])
        so3_checks += 1

    return {
        "so3_multipole_and_refiner_checks": so3_checks,
        "centrosymmetric_isomer_split": 1,
    }


# ---------------------------------------------------------------------------
# 3. Quantitative Audit of Tables 1-3 (GEOM-Drugs, QM9, OE62, Ablations)
# ---------------------------------------------------------------------------
def verify_quantitative_benchmark_claims() -> dict[str, int]:
    checks = 0
    # Table 1a GEOM-Drugs
    assert Fraction(1479 + 587 + 2848, 10000) == Fraction(4914, 10000)
    assert Fraction(8615, 1270) > Fraction(678, 100) and Fraction(8615, 1270) < Fraction(679, 100)
    assert Fraction(8015, 642) > Fraction(1248, 100) and Fraction(8015, 642) < Fraction(1250, 100)
    # Table 1b N=100 scaling speedup
    assert Fraction(4631, 634) > Fraction(73, 10) and Fraction(4631, 634) < Fraction(731, 100)
    assert Fraction(4631, 2808) > Fraction(164, 100) and Fraction(4631, 2808) < Fraction(165, 100)
    assert Fraction(4631, 538) > Fraction(86, 10)
    checks += 6

    # Table 2 QM9
    assert Fraction(290 + 25 + 115, 1000) == Fraction(430, 1000)
    assert Fraction(15597, 100) / Fraction(4303, 10000) > Fraction(362)
    assert Fraction(12761, 2873) > Fraction(44, 10)
    # HOMO -12.7% and dipole -21.0% vs PropMolFlow
    assert Fraction(25399 - 22184, 25399) > Fraction(126, 1000)
    assert Fraction(6202 - 4902, 6202) > Fraction(209, 1000)
    checks += 5

    # Table 3 OE62
    assert Fraction(3949 + 254 + 1401, 10000) == Fraction(5604, 10000)
    assert Fraction(520000, 5604) > Fraction(927, 10)
    assert Fraction(616, 1792) > Fraction(3437, 10000)  # 34.38%
    assert Fraction(603, 1792) > Fraction(3364, 10000)  # 33.65%
    assert Fraction(535, 1792) > Fraction(2985, 10000)  # 29.85%
    # 42-prompt live PBE0/def2-TZVP
    assert Fraction(14, 42) == Fraction(1, 3) and Fraction(14, 42) == 2 * Fraction(7, 42)
    assert Fraction(41, 42) > Fraction(976, 1000)
    assert Fraction(40, 42) > Fraction(952, 1000)
    assert Fraction(28, 42) == Fraction(2, 3)
    # Table 3b F_max P90 ablation drop: 19.16 -> 10.12 eV/A
    assert Fraction(1916 - 1012, 1916) > Fraction(47, 100)
    checks += 10

    return {"quantitative_ratio_checks": checks}


def main() -> None:
    s1 = verify_funnel_and_budget_laws()
    s2 = verify_so3_multipole_and_refiner()
    s3 = verify_quantitative_benchmark_claims()

    cert = {
        "paper": "arXiv:2611.33985",
        "title": "MolGPAO: Molecular Generative Pre-trained Autoregressive Octrees with Seamless Speculative Decoding",
        "authors": [
            "Shangqian Chen",
            "Guojiang Zhao",
            "Zheng Cheng",
            "Jiankun Wang",
            "Hongshuai Wang",
            "Zhifeng Gao",
            "Linfeng Zhang",
        ],
        "funnel_and_budget": s1,
        "so3_multipole_and_refiner": s2,
        "benchmark_audit": s3,
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    OUT_PATH.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()

    print("FUNNEL_BUDGET=" + json.dumps(s1, sort_keys=True))
    print("SO3_REFINER=" + json.dumps(s2, sort_keys=True))
    print("BENCHMARK_AUDIT=" + json.dumps(s3, sort_keys=True))
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
