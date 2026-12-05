"""
verify_universal_epp.py
Zero-float exact integer/rational verification of arXiv:2612.06288
("Universality of Entanglement Purification")
by Allen Zang, Xinan Chen, Eric Chitambar, Martin Suchara, and Tian Zhong.
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path


def ldlt_is_psd(M):
    """Exact pure-Q symmetric LDL^T check for positive semidefiniteness (zero floats)."""
    n = len(M)
    L = [[Fraction(0)] * n for _ in range(n)]
    D = [Fraction(0)] * n
    for i in range(n):
        L[i][i] = Fraction(1)
        s = M[i][i] - sum(L[i][k] * L[i][k] * D[k] for k in range(i))
        if s < 0:
            return False, s
        D[i] = s
        if s > 0:
            for j in range(i + 1, n):
                num = M[j][i] - sum(L[j][k] * L[i][k] * D[k] for k in range(i))
                L[j][i] = num / s
        else:
            for j in range(i + 1, n):
                num = M[j][i] - sum(L[j][k] * L[i][k] * D[k] for k in range(i))
                if num != 0:
                    return False, -abs(num)
    return True, min(D)


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A))] for i in range(len(A))]


def mat_scale(c, A):
    return [[c * x for x in row] for row in A]


def kron(A, B):
    ma, na = len(A), len(A[0])
    mb, nb = len(B), len(B[0])
    out = [[Fraction(0)] * (na * nb) for _ in range(ma * mb)]
    for ia in range(ma):
        for ja in range(na):
            if A[ia][ja] == 0:
                continue
            for ib in range(mb):
                for jb in range(nb):
                    out[ia * mb + ib][ja * nb + jb] = A[ia][ja] * B[ib][jb]
    return out


def eye_q(n):
    return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]


def bell_projector_q(d):
    D = d * d
    P = [[Fraction(0)] * D for _ in range(D)]
    for i in range(d):
        for j in range(d):
            P[i * d + i][j * d + j] = Fraction(1, d)
    return P


def partial_transpose_bipartite(M, dims):
    """Partial transpose on Alice subsystems given list of local dimensions [(dA, dB), ...]."""
    total = 1
    for da, db in dims:
        total *= da * db
    assert len(M) == total
    # Build strides
    strides = []
    cur = 1
    for da, db in reversed(dims):
        strides.append((cur * db, cur, da, db))
        cur *= da * db
    strides.reverse()

    out = [[Fraction(0)] * total for _ in range(total)]
    for r in range(total):
        for c in range(total):
            v = M[r][c]
            if v == 0:
                continue
            # Swap Alice indices between r and c across every subsystem pair
            nr, nc = r, c
            diff_r = 0
            diff_c = 0
            for sa, sb, da, db in strides:
                ar = (r // sa) % da
                ac = (c // sa) % da
                diff_r += (ac - ar) * sa
                diff_c += (ar - ac) * sa
            out[r + diff_r][c + diff_c] = v
    return out


def main():
    # 1. Isotropic state Peres-Horodecki partial transpose check for d = 2, 3 (Theorem thm:bell threshold 1/d)
    iso_pt_checks = {}
    for d in (2, 3):
        D = d * d
        P = bell_projector_q(d)
        I = eye_q(D)
        Q = mat_add(I, mat_scale(Fraction(-1), P))
        # Exact PT eigenvalues on Omega_x = x P + (1-x)/(d^2-1) Q:
        # P^Gamma has eigenvalues +1/d and -1/d. Q^Gamma = I - P^Gamma has 1 - 1/d and 1 + 1/d.
        # Symmetric eig: x/d + (1-x)/(d^2-1)*(1-1/d) >= 0; Antisym eig: -x/d + (1-x)/(d^2-1)*(1+1/d) >= 0 <=> x <= 1/d!
        for x, expected in [(Fraction(1, d), True), (Fraction(1, d) + Fraction(1, 100), False)]:
            w = mat_add(mat_scale(x, P), mat_scale((1 - x) / (D - 1), Q))
            w_pt = partial_transpose_bipartite(w, [(d, d)])
            ok, _ = ldlt_is_psd(w_pt)
            assert ok == expected
        iso_pt_checks[f"d{d}"] = f"1/{d}"

    # 2. Explicit 64x64 Choi operator J_s & J_s^Gamma check for 2-qubit Bell 2->1 PPT protocol (Thm thm:ppt)
    # P on d=2 (4x4), n=2, k=1 => D=4, lambda_{2,1} = 3 * (1/2)/(3/2) = 1, tau_{2,1} = 1/2
    P2 = bell_projector_q(2)
    I4 = eye_q(4)
    Q2 = mat_add(I4, mat_scale(Fraction(-1), P2))
    Pn = kron(P2, P2)
    Qn = kron(Q2, Q2)
    Pk = P2
    I_out = I4
    Q_out = mat_add(I_out, mat_scale(Fraction(-1), Pk))
    lam_bell_2_1 = Fraction(3, 1) * (Fraction(1, 2) / Fraction(3, 2))
    assert lam_bell_2_1 == 1
    kappa = Fraction(1, 2) / (1 + lam_bell_2_1 * Fraction(9, 4))
    assert kappa == Fraction(2, 13)

    Js_opt = mat_scale(kappa, mat_add(kron(Pn, Pk), mat_scale(lam_bell_2_1 / 3, kron(Qn, Q_out))))
    Js_opt_pt = partial_transpose_bipartite(Js_opt, [(2, 2), (2, 2), (2, 2)])
    ok_opt, min_d_opt = ldlt_is_psd(Js_opt_pt)
    assert ok_opt and min_d_opt == 0

    # Strict optimality of lambda=1: lambda = 9/10 violates PPT!
    Js_sub = mat_scale(kappa, mat_add(kron(Pn, Pk), mat_scale(Fraction(9, 10) / 3, kron(Qn, Q_out))))
    Js_sub_pt = partial_transpose_bipartite(Js_sub, [(2, 2), (2, 2), (2, 2)])
    ok_sub, neg_diag = ldlt_is_psd(Js_sub_pt)
    assert not ok_sub and neg_diag < 0

    # Failure branch I_16 - kappa*(Pn + Qn) PPT check across 64x64? Actually check 16x16 failure effect operator (I - kappa M)^Gamma >= 0
    M_eff = mat_add(Pn, mat_scale(lam_bell_2_1, Qn))
    I16 = eye_q(16)
    F_eff = mat_add(I16, mat_scale(-kappa, M_eff))
    F_eff_pt = partial_transpose_bipartite(F_eff, [(2, 2), (2, 2)])
    # Must satisfy (I - kappa M)^Gamma >= 1/2 I => (I - kappa M)^Gamma - 1/2 I PSD
    F_half = mat_add(F_eff_pt, mat_scale(Fraction(-1, 2), I16))
    ok_fail, min_d_fail = ldlt_is_psd(F_half)
    assert ok_fail and min_d_fail > 0

    # 3. 3-qubit GHZ (D=8) & connected graph states (eq:mp-ghz, lines 3090-3093)
    ghz_checks = {}
    for (n, k, exp_lam, exp_tau) in [
        (2, 1, Fraction(7, 3), Fraction(7, 10)),
        (2, 2, Fraction(63, 5), Fraction(63, 73)),
        (3, 1, Fraction(7, 3), None),
        (4, 1, Fraction(7, 3), None),
    ]:
        D = 8
        lam = Fraction(D ** k - 1, 2 ** k + 1)
        assert lam == exp_lam
        # Note tau equation: (lam/k)^(1/(n-1)) / (1 + (lam/k)^(1/(n-1))) simplifies identically when n=2
        if n == 2:
            r = lam / k
            tau = r / (1 + r)
            assert tau == exp_tau
            ghz_checks[f"n{n}_k{k}"] = {"lambda": str(lam), "tau": str(tau)}
    # Verify F1=19/20, F2=9/10 => F_joint = 95/102, F_eff^2 = 95/102 > (19/20)^2
    f1, f2 = Fraction(19, 20), Fraction(9, 10)
    lam22 = Fraction(63, 5)
    fjoint = (f1 * f2) / (f1 * f2 + lam22 * (1 - f1) * (1 - f2))
    assert fjoint == Fraction(95, 102)
    assert fjoint > f1 * f1 and fjoint - f1 * f1 == Fraction(589, 20400)

    # 4. Eq. (mp-first-sign >= mp-second-sign) polynomial identity verified across rational (s,t,k)
    for s in [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)]:
        for t in [Fraction(1, 4), Fraction(1, 2)]:
            for k in (1, 2, 3, 4):
                lhs = (1 + t) * (1 - s ** k) - (1 - s) * (1 + t * (s ** (k - 1)))
                rhs = (s + t) * (1 - s ** (k - 1))
                assert lhs == rhs and lhs >= 0

    # 5. Fixed-excitation W3 ordered filter (eq:w3-filter) & unordered Wm LOCC sharpness (prop:wstate(i))
    m_w3 = 3
    u_w3 = Fraction(1, 2)
    beta_w3 = ((1 + u_w3) ** m_w3 / (u_w3 ** 1) - 1) / (2 ** m_w3 - 1)
    assert beta_w3 == Fraction(23, 28)
    for F in [Fraction(1, 2), Fraction(7, 10), Fraction(9, 10)]:
        fout = F / (F + beta_w3 * (1 - F))
        f_vac = F / (2 - F)
        assert fout > F and f_vac < F

    w_unordered_betas = {}
    for m in (3, 4, 5, 6, 7, 8):
        beta_m = (Fraction(m ** m, (m - 1) ** (m - 1)) - 1) / (2 ** m - 1)
        w_unordered_betas[m] = str(beta_m)
        if m <= 4:
            assert beta_m > Fraction(1, 2)
        else:
            assert beta_m < Fraction(1, 2)
    # Explicit unordered test at m=5: F1 = 3/4, F2 = 1/2 => Fout > max(F1, F2) = 3/4!
    b5 = Fraction(5 ** 5, 4 ** 4) - 1
    b5 /= 31
    assert b5 == Fraction(2869, 7936) and b5 < Fraction(1, 2)
    o1, o2 = Fraction(3, 1), Fraction(1, 1)
    o_out = (o1 + o2) / (2 * b5)
    assert o_out == Fraction(15872, 2869) and o_out > max(o1, o2)

    # 6. Vacuum-excitation W_m amplitude a_m^2 = ((m-1)!)^2 / (m*(m-1))^{m-1} (prop:wstate(ii))
    vac_a2 = {}
    for m in (2, 3, 4, 5):
        fact = 1
        for i in range(1, m):
            fact *= i
        a2 = Fraction(fact * fact, (m * (m - 1)) ** (m - 1))
        assert 0 < a2 <= Fraction(1, 2)
        vac_a2[m] = str(a2)

    cert = {
        "paper": "arXiv:2612.06288",
        "title": "Universality of Entanglement Purification",
        "authors": ["Allen Zang", "Xinan Chen", "Eric Chitambar", "Martin Suchara", "Tian Zhong"],
        "checks": {
            "isotropic_pt_thresholds": iso_pt_checks,
            "choi_64x64_bell_2_1": {
                "lambda": "1",
                "kappa": str(kappa),
                "Js_PT_PSD_minD": str(min_d_opt),
                "suboptimal_lambda_9_10_PT_PSD": ok_sub,
                "failure_PT_above_half_I": ok_fail,
            },
            "ghz_3qubit": ghz_checks,
            "ghz_2_2_witness": {"F1": "19/20", "F2": "9/10", "Fjoint": str(fjoint), "excess": "589/20400"},
            "w3_ordered_beta": str(beta_w3),
            "wm_unordered_betas": w_unordered_betas,
            "w5_unordered_odds_out": str(o_out),
            "wm_vacuum_prob_factor": vac_a2,
        },
        "overall": "ALL PASS",
    }
    out_path = Path(__file__).with_name("cert_universal_epp.json")
    out_bytes = (json.dumps(cert, indent=2) + "\n").encode("utf-8")
    out_path.write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    print(f"CHOI64_PT_PSD={ok_opt} SUBOPT_FAILS={not ok_sub} FAIL_GE_HALF={ok_fail}")
    print(f"GHZ_TAU={ghz_checks['n2_k1']['tau']},{ghz_checks['n2_k2']['tau']} FJOINT={fjoint}")
    print(f"W3_BETA={beta_w3} W5_BETA={b5} O_OUT={o_out}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
