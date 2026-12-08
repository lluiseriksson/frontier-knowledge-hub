"""Exact-Q verifier for arXiv:2612.07571 (Stochastic Sandpile on Z Mixing).

Zero-float pure stdlib verification using fractions.Fraction and hashlib.
"""

from fractions import Fraction
import hashlib
import itertools
import json


def solve_signed_harmonic(m, delta):
    """Exact Gaussian elimination over Q for h(0)=h(m)=1, 2*h(x) - d_x*(h(x-1)+h(x+1)) = 0."""
    n = m - 1
    A = [[Fraction(0)] * n for _ in range(n)]
    b = [Fraction(0)] * n
    for idx in range(n):
        x = idx + 1
        d = delta[idx]
        A[idx][idx] = Fraction(2)
        if x - 1 >= 1:
            A[idx][idx - 1] = Fraction(-d)
        else:
            b[idx] += Fraction(d) * Fraction(1)
        if x + 1 <= m - 1:
            A[idx][idx + 1] = Fraction(-d)
        else:
            b[idx] += Fraction(d) * Fraction(1)
    M = [A[r] + [b[r]] for r in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        p = M[col][col]
        M[col] = [val / p for val in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][c] - f * M[col][c] for c in range(n + 1)]
    inner = [M[r][n] for r in range(n)]
    return [Fraction(1)] + inner + [Fraction(1)]


def solve_transition_matrix_Pm(m):
    """Build exact transition matrix P_m on {0,1}^{m-1} over Q via linear system for absorbing stationary stabilization."""
    n = m - 1
    states = list(itertools.product([0, 1], repeat=n))
    st_idx = {s: i for i, s in enumerate(states)}

    def stabilize_dist(cfg):
        """Solve exact Markov absorbing distribution over stable states {0,1}^n via (I - Q) X = R."""
        cfg = tuple(cfg)
        if all(v <= 1 for v in cfg):
            return {cfg: Fraction(1)}
        # BFS over reachable transient states (particle count only stays <= sum(cfg) so space is finite & tiny)
        transient = []
        seen_tr = set()
        queue = [cfg]
        while queue:
            cur = queue.pop(0)
            if cur in seen_tr:
                continue
            seen_tr.add(cur)
            transient.append(cur)
            v = next(i for i, val in enumerate(cur) if val >= 2)
            base = list(cur)
            base[v] -= 2
            for d1 in (-1, 1):
                for d2 in (-1, 1):
                    nc = list(base)
                    if 0 <= v + d1 < n:
                        nc[v + d1] += 1
                    if 0 <= v + d2 < n:
                        nc[v + d2] += 1
                    tnc = tuple(nc)
                    if not all(val <= 1 for val in tnc) and tnc not in seen_tr:
                        queue.append(tnc)

        tr_idx = {s: i for i, s in enumerate(transient)}
        k_tr = len(transient)
        # Build (I - Q) and RHS R[:, s_idx] simultaneously for all stable target states
        aug = [[Fraction(1) if r == c else Fraction(0) for c in range(k_tr)] + [Fraction(0)] * len(states) for r in range(k_tr)]
        for r, cur in enumerate(transient):
            v = next(i for i, val in enumerate(cur) if val >= 2)
            base = list(cur)
            base[v] -= 2
            for d1 in (-1, 1):
                for d2 in (-1, 1):
                    nc = list(base)
                    if 0 <= v + d1 < n:
                        nc[v + d1] += 1
                    if 0 <= v + d2 < n:
                        nc[v + d2] += 1
                    tnc = tuple(nc)
                    if all(val <= 1 for val in tnc):
                        aug[r][k_tr + st_idx[tnc]] += Fraction(1, 4)
                    else:
                        aug[r][tr_idx[tnc]] -= Fraction(1, 4)

        cols = k_tr + len(states)
        for col in range(k_tr):
            piv = next(r for r in range(col, k_tr) if aug[r][col] != 0)
            if piv != col:
                aug[col], aug[piv] = aug[piv], aug[col]
            p = aug[col][col]
            aug[col] = [val / p for val in aug[col]]
            for r in range(k_tr):
                if r != col and aug[r][col] != 0:
                    f = aug[r][col]
                    aug[r] = [aug[r][c] - f * aug[col][c] for c in range(cols)]
        # Row 0 corresponds to starting state cfg
        return {states[j]: aug[0][k_tr + j] for j in range(len(states)) if aug[0][k_tr + j] != 0}

    P = [[Fraction(0)] * len(states) for _ in range(len(states))]
    for i, s in enumerate(states):
        # Uniform choice over {0, ..., m} => m + 1 choices
        for site in range(m + 1):
            if site == 0 or site == m:
                P[i][i] += Fraction(1, m + 1)
            else:
                nc = list(s)
                nc[site - 1] += 1
                dist = stabilize_dist(nc)
                for tgt, pr in dist.items():
                    P[i][st_idx[tgt]] += Fraction(1, m + 1) * pr
    return states, P


def run_checks():
    checks = []

    def check(name, cond, detail):
        if not cond:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append({"name": name, "ok": True, "detail": str(detail)})

    # 1. Exhaustive spectral & piecewise-affine u_delta verification across m=3,4,5,6
    for m in [3, 4, 5, 6]:
        distinct_f = set()
        for delta in itertools.product([-1, 1], repeat=m - 1):
            h = solve_signed_harmonic(m, delta)
            lam = sum(h) / Fraction(m + 1)
            u = [(Fraction(1) - hx) / Fraction(2) for hx in h]
            check(f"h_bound_m={m}_d={delta}", all(Fraction(-1) <= hx <= Fraction(1) for hx in h), h)
            if not all(d == 1 for d in delta):
                check(f"spectral_gap_m={m}_d={delta}", Fraction(-1, 3) <= lam <= Fraction(3, 5), lam)
                # Affine trapezoid formula eq:udelta
                minus_sites = [0] + [x for x in range(1, m) if delta[x - 1] == -1] + [m]
                trap_sum = sum(
                    Fraction(minus_sites[i + 1] - minus_sites[i]) * (u[minus_sites[i]] + u[minus_sites[i + 1]])
                    for i in range(len(minus_sites) - 1)
                ) / Fraction(2)
                check(f"trapezoid_udelta_m={m}_d={delta}", sum(u) == trap_sum, trap_sum)
            if m % 4 != 0:
                check(f"nonzero_all_h_4_not_div_m={m}_d={delta}", all(hx != 0 for hx in h), h)
            distinct_f.add(tuple(h[1:-1]))
        if m % 4 == 0:
            check(f"collapse_when_4_div_m={m}", len(distinct_f) < (1 << (m - 1)), len(distinct_f))
        else:
            check(f"all_distinct_when_4_ndiv_m={m}", len(distinct_f) == (1 << (m - 1)), len(distinct_f))

    # 2. Exact Markov matrix P_m eigenfunction equation P_m f_delta = lambda_delta f_delta (m=3, 4)
    for m in [3, 4]:
        states, P = solve_transition_matrix_Pm(m)
        # Verify row-stochastic exactness
        check(f"Pm_row_stochastic_m={m}", all(sum(row) == Fraction(1) for row in P), len(states))
        for delta in itertools.product([-1, 1], repeat=m - 1):
            h = solve_signed_harmonic(m, delta)
            lam = sum(h) / Fraction(m + 1)
            f_vec = []
            for s in states:
                val = Fraction(1)
                for idx, bit in enumerate(s):
                    if bit == 1:
                        val *= h[idx + 1]
                f_vec.append(val)
            Pf = [sum(P[i][j] * f_vec[j] for j in range(len(states))) for i in range(len(states))]
            expected = [lam * v for v in f_vec]
            check(f"Pm_exact_eigenfunction_m={m}_d={delta}", Pf == expected, lam)

    # 3. Sharpness family Proposition 2 (delta(1)=delta(2)=-1) for m in [3..12]
    for m in range(3, 13):
        delta = [-1, -1] + [1] * (m - 3)
        h = solve_signed_harmonic(m, delta)
        u = [(Fraction(1) - hx) / Fraction(2) for hx in h]
        u1_exp = Fraction(2 * (2 * m - 5), 5 * m - 12)
        ux_exp = [Fraction(2 * (m - x), 5 * m - 12) for x in range(2, m)]
        check(f"sharp_u_profile_m={m}", u[1] == u1_exp and u[2:-1] == ux_exp, u1_exp)
        lam = sum(h) / Fraction(m + 1)
        lam_closed = Fraction(3 * m * m - 9 * m + 4, (m + 1) * (5 * m - 12))
        gap_closed = Fraction(3, 5) - Fraction(8 * (3 * m - 7), 5 * (m + 1) * (5 * m - 12))
        check(f"sharp_lambda_closed_m={m}", lam == lam_closed == gap_closed, lam)

    # 4. Exact 4|m degeneracy formula (Proposition 3): h(x) = (4x - m - 4)/(3m - 4), h(q+1) = 0
    for q in [1, 2, 3, 4]:
        m = 4 * q
        delta = [-1] + [1] * (m - 2)
        h = solve_signed_harmonic(m, delta)
        expected = [Fraction(1)] + [Fraction(4 * x - m - 4, 3 * m - 4) for x in range(1, m)] + [Fraction(1)]
        check(f"4divm_explicit_zero_m={m}", h == expected and h[q + 1] == 0, (m, q + 1))

    payload = {
        "arxiv_id": "2612.07571",
        "check_count": len(checks),
        "checks": checks,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_checks()
