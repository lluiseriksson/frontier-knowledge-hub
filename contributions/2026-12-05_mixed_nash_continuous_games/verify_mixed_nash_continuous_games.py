"""Exact zero-float rational verifier for arXiv:2611.41274.

Weiguang Peng & NingNing Peng:
"The Reverse Mathematics of Mixed Nash Equilibria in Continuous Games".
Pure stdlib, zero floats, deterministic JSON certificate with SHA-256.
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


def poly_add(a: dict[int, Fraction], b: dict[int, Fraction]) -> dict[int, Fraction]:
    out = dict(a)
    for k, v in b.items():
        val = out.get(k, Fraction(0)) + v
        if val == 0:
            out.pop(k, None)
        else:
            out[k] = val
    return out


def poly_scale(a: dict[int, Fraction], c: Fraction) -> dict[int, Fraction]:
    if c == 0:
        return {}
    return {k: v * c for k, v in a.items() if v * c != 0}


def poly_mul(a: dict[int, Fraction], b: dict[int, Fraction]) -> dict[int, Fraction]:
    out: dict[int, Fraction] = {}
    for da, ca in a.items():
        for db, cb in b.items():
            d = da + db
            out[d] = out.get(d, Fraction(0)) + ca * cb
    return {k: v for k, v in out.items() if v != 0}


def poly_eval(a: dict[int, Fraction], x: Fraction) -> Fraction:
    if not a:
        return Fraction(0)
    max_d = max(a)
    acc = Fraction(0)
    for d in range(max_d, -1, -1):
        acc = acc * x + a.get(d, Fraction(0))
    return acc


def poly_leb(a: dict[int, Fraction]) -> Fraction:
    total = Fraction(0)
    for d, c in a.items():
        total += c * Fraction(1, d + 1)
    return total


def poly_c_norm(a: dict[int, Fraction]) -> Fraction:
    return sum((abs(v) for v in a.values()), Fraction(0))


def poly_nrm(a: dict[int, Fraction]) -> dict[int, Fraction]:
    return poly_scale(a, Fraction(1, 1) / (Fraction(1) + poly_c_norm(a)))


def rref_nullvector(rows: list[list[Fraction]]) -> list[Fraction]:
    """Return a canonical nonzero vector in the nullspace via exact RREF."""
    m = len(rows)
    n = len(rows[0])
    mat = [row[:] for row in rows]
    pivots: list[int] = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = Fraction(1) / mat[r][c]
        mat[r] = [v * inv for v in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] != 0:
                factor = mat[i][c]
                mat[i] = [mat[i][j] - factor * mat[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
    free_cols = [c for c in range(n) if c not in pivots]
    assert free_cols, "Expected at least one free column"
    free_col = free_cols[0]
    vec = [Fraction(0)] * n
    vec[free_col] = Fraction(1)
    for pr, pc in enumerate(pivots):
        vec[pc] = -mat[pr][free_col]
    return vec


def build_orthogonal_v_family(count: int) -> tuple[list[dict[int, Fraction]], list[Fraction]]:
    """Construct V_0, ..., V_{count-1} as in Lemma lem:skewbasis."""
    vs: list[dict[int, Fraction]] = []
    zetas: list[Fraction] = []
    for n in range(count):
        exps = list(range(n + 1, 2 * n + 3))
        rows: list[list[Fraction]] = []
        # Orthogonal to 1
        rows.append([Fraction(1, e + 1) for e in exps])
        # Orthogonal to V_0 .. V_{n-1}
        for k in range(n):
            vk = vs[k]
            rows.append([
                sum(vk[d] * Fraction(1, d + e + 1) for d in vk)
                for e in exps
            ])
        raw = rref_nullvector(rows)
        poly = {exps[idx]: raw[idx] for idx in range(len(exps)) if raw[idx] != 0}
        # Normalize so |V_n|_c = 1
        cnorm = poly_c_norm(poly)
        assert cnorm > 0
        vn = poly_scale(poly, Fraction(1) / cnorm)
        vs.append(vn)
        zetas.append(poly_leb(poly_mul(vn, vn)))
    return vs, zetas


def sigma_of(n: int) -> str:
    if n == 0:
        return ""
    parent = (n - 1) // 2
    bit = "0" if n % 2 == 1 else "1"
    return sigma_of(parent) + bit


def is_prefix(a: str, b: str) -> bool:
    return b.startswith(a)


def b_weight(n: int) -> Fraction:
    dn = 4 * n + 2
    exp = n + (dn + 4) ** 2
    return Fraction(1, 1 << exp)


def verify_orthogonal_basis() -> tuple[list[dict[int, Fraction]], list[Fraction], dict[str, object]]:
    vs, zetas = build_orthogonal_v_family(8)
    ortho_checks = 0
    for n, vn in enumerate(vs):
        assert min(vn) >= n + 1
        assert max(vn) <= 2 * n + 2
        assert poly_c_norm(vn) == Fraction(1)
        assert poly_leb(vn) == Fraction(0)
        assert zetas[n] > 0
        ortho_checks += 4
        for k in range(n):
            assert poly_leb(poly_mul(vn, vs[k])) == Fraction(0)
            ortho_checks += 1
    e_polys = [vs[2 * i] for i in range(4)]
    o_polys = [vs[2 * i + 1] for i in range(4)]
    cross_checks = 0
    for ei in e_polys:
        for oj in o_polys:
            assert poly_leb(poly_mul(ei, oj)) == Fraction(0)
            cross_checks += 1
    summary = {
        "count": len(vs),
        "ortho_checks": ortho_checks,
        "cross_checks": cross_checks,
        "zeta_0": str(zetas[0]),
        "zeta_1": str(zetas[1]),
        "zeta_2": str(zetas[2]),
        "zeta_3": str(zetas[3]),
    }
    return vs, zetas, summary


def verify_entire_kernel_and_flows(vs: list[dict[int, Fraction]], zetas: list[Fraction]) -> dict[str, object]:
    # Tree T: paths starting with "00" or "101" inside length <= 4
    allowed_paths = ["0000", "1010", "1011"]
    tree_nodes: set[str] = {""}
    for p in allowed_paths:
        for k in range(1, len(p) + 1):
            tree_nodes.add(p[:k])

    # Use E_0..E_3 (from vs[0], vs[2], vs[4], vs[6]) and O_0..O_2 (vs[1], vs[3], vs[5])
    # Wait: E_{2n+2} needs indices up to 2*(1)+2 = 4 if we do n=0,1; build count=14 for full n<=2 coverage!
    vs_big, zetas_big = build_orthogonal_v_family(14)
    # E_n = V_{2n} for n=0..6 (up to V_12), O_j = V_{2j+1} for j=0..5 (up to V_11)
    e_fam = [vs_big[2 * n] for n in range(7)]
    o_fam = [vs_big[2 * j + 1] for j in range(6)]
    b_fam = [b_weight(n) for n in range(7)]
    theta_fam = [b_fam[n] * zetas_big[2 * n] for n in range(7)]

    # Check sum b_n < 1/4
    assert sum(b_fam) < Fraction(1, 4)

    # Check h_s bounds and rho_s annihilator for tau_2 = "000" (s=2)
    tau_2 = "000"
    h_2: dict[int, Fraction] = {0: Fraction(1)}
    for n in range(7):
        if is_prefix(sigma_of(n), tau_2):
            h_2 = poly_add(h_2, poly_scale(e_fam[n], b_fam[n]))
    assert poly_leb(h_2) == Fraction(1)
    grid_checks = 0
    for q in range(21):
        val = poly_eval(h_2, Fraction(q, 20))
        assert Fraction(3, 4) <= val <= Fraction(5, 4)
        grid_checks += 1

    # Construct r_j for j in 0..4 (covering root r_0, flow r_1 (n=0), dead r_2 (n=0), flow r_3 (n=1), dead r_4 (n=1))
    r_fam: list[dict[int, Fraction]] = []
    r_fam.append(poly_add(e_fam[0], {0: -theta_fam[0]}))  # r_0
    for n in range(2):
        # r_{2n+1}: E_n/theta_n - E_{2n+1}/theta_{2n+1} - E_{2n+2}/theta_{2n+2}
        rn1 = poly_add(
            poly_scale(e_fam[n], Fraction(1) / theta_fam[n]),
            poly_add(
                poly_scale(e_fam[2 * n + 1], -Fraction(1) / theta_fam[2 * n + 1]),
                poly_scale(e_fam[2 * n + 2], -Fraction(1) / theta_fam[2 * n + 2]),
            ),
        )
        r_fam.append(rn1)
        # r_{2n+2}: E_n/theta_n if sigma_n not in T else 0
        if sigma_of(n) not in tree_nodes:
            rn2 = poly_scale(e_fam[n], Fraction(1) / theta_fam[n])
        else:
            rn2 = {}
        r_fam.append(rn2)

    f_fam = [poly_nrm(r) for r in r_fam]
    for fj in f_fam:
        assert poly_c_norm(fj) <= Fraction(1)

    # Verify rho_2(O_j) = 0 for all j and rho_2(f_j) = 0 for j < 2 (and j=2,4)
    annihilator_checks = 0
    for oj in o_fam:
        assert poly_leb(poly_mul(oj, h_2)) == Fraction(0)
        annihilator_checks += 1
    for j in [0, 1, 2, 4]:
        assert poly_leb(poly_mul(f_fam[j], h_2)) == Fraction(0)
        annihilator_checks += 1

    # Construct exact bivariate A_{T,<5}(x, y) and check Taylor cutoff 2j+2 <= max(a,b), skew-symmetry, radius bounds
    d_fam = [max([0, *f_fam[j].keys(), *o_fam[j].keys()]) for j in range(5)]
    w_fam = [Fraction(1, 1 << (j + (d_fam[j] + 4) ** 2)) for j in range(5)]
    coeffs: dict[tuple[int, int], Fraction] = {}
    stage_contrib_checks = 0
    for j in range(5):
        fj, oj, wj = f_fam[j], o_fam[j], w_fam[j]
        for a, ca in fj.items():
            for b, cb in oj.items():
                assert max(a, b) >= 2 * j + 2
                stage_contrib_checks += 1
                coeffs[(a, b)] = coeffs.get((a, b), Fraction(0)) + wj * ca * cb
                coeffs[(b, a)] = coeffs.get((b, a), Fraction(0)) - wj * ca * cb
    coeffs = {k: v for k, v in coeffs.items() if v != 0}

    skew_checks = 0
    for (a, b), val in coeffs.items():
        assert coeffs.get((b, a), Fraction(0)) == -val
        assert coeffs.get((a, a), Fraction(0)) == Fraction(0)
        skew_checks += 1

    # Radius norms ||A||_R <= 2^{R^2 - 0 + 2} and ||A||_2 <= 2^{-14}
    radius_checks = 0
    for R in [1, 2, 3]:
        norm_r = sum(abs(v) * (Fraction(R) ** (a + b)) for (a, b), v in coeffs.items())
        assert norm_r <= Fraction(1 << (R * R + 2))
        if R == 2:
            assert norm_r <= Fraction(1, 1 << 14)
        radius_checks += 1

    # Verify Eq. (eq:skewextract): Leb(O_j(x) A(x, y))_mu == -w_j * zeta_{2j+1} * mu(f_j)
    # Test against discrete rational functional mu = 1/3 delta_{1/4} + 2/3 delta_{3/4}
    mu_pts = [(Fraction(1, 4), Fraction(1, 3)), (Fraction(3, 4), Fraction(2, 3))]
    extract_checks = 0
    for j in range(5):
        # Compute sum_y weight_y * int_0^1 O_j(x) A(x, y) dx exactly
        lhs = Fraction(0)
        for y, wy in mu_pts:
            # Polynomial in x for fixed y
            ax: dict[int, Fraction] = {}
            for (a, b), v in coeffs.items():
                ax[a] = ax.get(a, Fraction(0)) + v * (y ** b)
            lhs += wy * poly_leb(poly_mul(o_fam[j], ax))
        rhs = -w_fam[j] * zetas_big[2 * j + 1] * sum(wy * poly_eval(f_fam[j], y) for y, wy in mu_pts)
        assert lhs == rhs
        extract_checks += 1

    return {
        "tree_size": len(tree_nodes),
        "grid_checks": grid_checks,
        "annihilator_checks": annihilator_checks,
        "stage_contrib_checks": stage_contrib_checks,
        "skew_checks": skew_checks,
        "radius_checks": radius_checks,
        "extract_checks": extract_checks,
        "nonzero_taylor_terms": len(coeffs),
    }


def verify_signed_flowpath_and_cantor() -> dict[str, object]:
    """Verify Lemma lem:flowpath (signed tree flow) and Cantor 1-Lipschitz u_T."""
    # Depth-5 prefix-closed tree with infinite-style valid backbone "01010" + dead end "11"
    valid_path = "01010"
    tree_nodes = {valid_path[:k] for k in range(len(valid_path) + 1)} | {"1", "11"}
    # Build a *signed* flow on tree_nodes of depth 5 where "11" has negative flow canceled later?
    # Better: split mass at root into a_("0") = +3, a_("1") = -2 (a_("") = +1)!
    # Under "1" -> "10" (not in T -> 0), "11" -> -2, and "11" terminates? No, off T must be 0,
    # so make "11" go deeper or branch: put "10101", "11010" with +5 / -7?
    # Let's construct a full signed flow on two valid branches of depth 5:
    # Branch A = "01010" carries +7; Branch B = "11010" carries -6 (wait: let's kill Branch B at "110" vs keep valid):
    # Even better: give Branch A "01010" value +3 and Branch B "10101" value -2 -> sum = +1!
    branch_a = "01010"
    branch_b = "10101"
    tree_nodes = {branch_a[:k] for k in range(len(branch_a) + 1)} | {branch_b[:k] for k in range(len(branch_b) + 1)}
    flow: dict[str, Fraction] = {}
    for p, val in [(branch_a, Fraction(3)), (branch_b, Fraction(-2))]:
        for k in range(len(p) + 1):
            pref = p[:k]
            flow[pref] = flow.get(pref, Fraction(0)) + val

    assert flow[""] == Fraction(1)
    # Check Kirchhoff identity for all nodes of length < 5
    kirchhoff_checks = 0
    for d in range(5):
        for bits in itertools.product("01", repeat=d):
            s = "".join(bits)
            val = flow.get(s, Fraction(0))
            if s not in tree_nodes:
                assert val == 0
            else:
                assert val == flow.get(s + "0", Fraction(0)) + flow.get(s + "1", Fraction(0))
            kirchhoff_checks += 1

    # Run Lemma lem:flowpath deterministic approximation-extraction loop
    cur = ""
    eta = Fraction(1, 2)
    extracted = [cur]
    for _step in range(5):
        assert abs(flow.get(cur, Fraction(0))) > eta
        # Exact value within eta/8 works directly (0 error <= eta/8)
        a0 = flow.get(cur + "0", Fraction(0))
        a1 = flow.get(cur + "1", Fraction(0))
        if abs(a0) > Fraction(3, 8) * eta:
            cur = cur + "0"
        else:
            assert abs(a1) > Fraction(3, 8) * eta
            cur = cur + "1"
        eta = eta / 4
        assert abs(flow.get(cur, Fraction(0))) > eta
        assert cur in tree_nodes
        extracted.append(cur)

    # Verify Proposition prop:lowercantor: 1-Lipschitz u_T(x) = -sum_{m>=1} 2^{-m} 1[x|m not in T]
    def u_t(x: str) -> Fraction:
        return -sum(
            (Fraction(1, 1 << m) for m in range(1, len(x) + 1) if x[:m] not in tree_nodes),
            Fraction(0),
        )

    lipschitz_checks = 0
    strings = ["".join(bits) for bits in itertools.product("01", repeat=5)]
    for x in strings:
        ux = u_t(x)
        assert Fraction(-1) <= ux <= Fraction(0)
        for y in strings:
            if x == y:
                continue
            k = 0
            while x[k] == y[k]:
                k += 1
            dist = Fraction(1, 1 << k)
            assert abs(ux - u_t(y)) <= dist
            lipschitz_checks += 1

    return {
        "kirchhoff_checks": kirchhoff_checks,
        "extracted_leaf": extracted[-1],
        "lipschitz_checks": lipschitz_checks,
    }


def verify_skew_diagonal_and_rational_regret() -> dict[str, object]:
    """Verify Lemma lem:skewdiagonal & rational approximate equilibrium search."""
    # Skew-symmetric rock-paper-scissors matrix (3x3 exact rationals)
    mat = [
        [Fraction(0), Fraction(-1), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(-1)],
        [Fraction(-1), Fraction(1), Fraction(0)],
    ]
    mu = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    nu = [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    val = sum(mu[i] * mat[i][j] * nu[j] for i in range(3) for j in range(3))
    assert val == Fraction(0)
    diag_mu = sum(mu[i] * mat[i][j] * mu[j] for i in range(3) for j in range(3))
    assert diag_mu == Fraction(0)
    # Row & column deviations <= 0
    dev_checks = 0
    for x in range(3):
        row_dev = sum(mat[x][j] * nu[j] for j in range(3))
        col_dev = sum(mu[i] * (-mat[i][x]) for i in range(3))
        assert row_dev <= Fraction(0)
        assert col_dev <= Fraction(0)
        dev_checks += 2

    # Asymmetric perturbation tested for rational finite-support epsilon-equilibrium search (eta = 1/6)
    # Two-player game matrix A, B over 2x2 actions on denominator grid D = 6
    pay_a = [[Fraction(3), Fraction(0)], [Fraction(5), Fraction(1)]]
    pay_b = [[Fraction(3), Fraction(5)], [Fraction(0), Fraction(1)]]
    found = None
    grid_trials = 0
    for p in range(7):
        for q in range(7):
            grid_trials += 1
            x = [Fraction(p, 6), Fraction(6 - p, 6)]
            y = [Fraction(q, 6), Fraction(6 - q, 6)]
            ea = sum(x[i] * pay_a[i][j] * y[j] for i in range(2) for j in range(2))
            eb = sum(x[i] * pay_b[i][j] * y[j] for i in range(2) for j in range(2))
            reg_a = max(sum(pay_a[i][j] * y[j] for j in range(2)) - ea for i in range(2))
            reg_b = max(sum(x[i] * pay_b[i][j] for i in range(2)) - eb for j in range(2))
            if reg_a < Fraction(1, 6) and reg_b < Fraction(1, 6):
                found = (str(x[0]), str(y[0]), str(reg_a), str(reg_b))
                break
        if found is not None:
            break
    assert found is not None
    return {
        "skew_dev_checks": dev_checks,
        "rational_search_trials": grid_trials,
        "found_profile": found,
    }


def main() -> int:
    vs, zetas, ortho = verify_orthogonal_basis()
    entire = verify_entire_kernel_and_flows(vs, zetas)
    cantor = verify_signed_flowpath_and_cantor()
    approx = verify_skew_diagonal_and_rational_regret()

    cert = {
        "arxiv": "2611.41274",
        "title": "The Reverse Mathematics of Mixed Nash Equilibria in Continuous Games",
        "zero_float": True,
        "orthogonal_basis": ortho,
        "entire_kernel": entire,
        "signed_flow_and_cantor": cantor,
        "skew_diagonal_and_approx": approx,
    }
    raw = json.dumps(cert, indent=2, sort_keys=True).encode("utf-8") + b"\n"
    out_path = Path(__file__).with_name("cert_mixed_nash_continuous_games.json")
    out_path.write_bytes(raw)
    digest = hashlib.sha256(raw).hexdigest()
    print(f"CERT_SHA256={digest}")
    print(f"ORTHO_CHECKS={ortho['ortho_checks']} CROSS_CHECKS={ortho['cross_checks']}")
    print(
        f"STAGE_CONTRIB={entire['stage_contrib_checks']} SKEW={entire['skew_checks']} "
        f"ANNIHILATOR={entire['annihilator_checks']} EXTRACT={entire['extract_checks']}"
    )
    print(
        f"KIRCHHOFF={cantor['kirchhoff_checks']} LIPSCHITZ={cantor['lipschitz_checks']} "
        f"LEAF={cantor['extracted_leaf']}"
    )
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
