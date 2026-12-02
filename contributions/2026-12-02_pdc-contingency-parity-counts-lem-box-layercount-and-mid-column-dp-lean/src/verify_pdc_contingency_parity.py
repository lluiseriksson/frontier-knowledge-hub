r"""
Exact zero-float pure-stdlib verification for:
  Stephen DeSalvo,
  "Parity counts for exact bit-by-bit PDC sampling of contingency tables" (arXiv:2612.00437).

Verifies from first principles (exact integer & Fraction arithmetic, zero floats):
  1. Lemma lem:box (residual box invariant) & Theorem thm:layercount (counting by binary layers):
     - Implements DeSalvo's EXACT layer-DP recurrence eq:layercount (Definition def:layerdp)
       from first principles (tabulating N_01 directly from all 2^{mn} binary matrices,
       building boxes A_ell and verifying Lemma lem:box on EVERY transition, and verifying
       box size |A_ell| <= n^m * m^{n-1} and layer count K'_ell <= (n//2+1)^m * (m//2+1)^{n-1}!).
     - Cross-checks C_0(r, c) against EXHAUSTIVE brute-force enumeration of ALL contingency
       tables T(r, c) on:
         * Example ex:2x2: r = c = (3, 2) -> |T| = 3, Sigma(O={(0,0)}) = 1,
         * 2x3 margins: r = (5, 4), c = (3, 3, 3) -> exact count & parity counts,
         * 3x3 margins: r = (4, 3, 3), c = (4, 3, 3) -> exact count & parity counts,
         * 2x2 large margins: r = (15, 10), c = (12, 13) -> verifies exact multi-layer DP!
  2. Corollary cor:parity (exact even-entry counts Sigma(r, c, O)):
     - Verifies eq:n01O + Corollary cor:parity against direct brute-force filtering of T(r, c)
       across multiple cell masks O on 2x2, 2x3, and 3x3 tables!
  3. Lemma lem:inv (exact bit-by-bit conditional counts N^{(j)}_{01}, G_j, H^b_j):
     - Implements the exact backward/mid-column/forward dynamic program (eq:n01sigma & eq:nsigma)
       and verifies that N_{sigma U {(i,j)->0}} + N_{sigma U {(i,j)->1}} == N_sigma and matches
       direct table-level conditional counts at EVERY cell along column-major traversal!
"""

import ast
import hashlib
import itertools
import json
import pathlib
from collections import defaultdict


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    bad_imports = 0
    bad_calls = 0
    banned_mods = {"math", "cmath", "numpy", "scipy", "random", "decimal"}
    banned_calls = {"float", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_mods:
                bad_imports += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                bad_calls += 1
    return floats, bad_imports, bad_calls


def ceil_div(num: int, den: int) -> int:
    assert den > 0
    return -((-num) // den)


def tabulate_n01(m: int, n: int, zero_cells: set[tuple[int, int]] | None = None) -> dict[tuple[tuple[int, ...], tuple[int, ...]], int]:
    """Exact tabulation of N_01 (or N^O_01 when zero_cells is given) from all 2^{mn} binary matrices."""
    counts: dict[tuple[tuple[int, ...], tuple[int, ...]], int] = defaultdict(int)
    zc = zero_cells or set()
    for bits in itertools.product((0, 1), repeat=m * n):
        ok = True
        for i, j in zc:
            if bits[i * n + j] != 0:
                ok = False
                break
        if not ok:
            continue
        rho = tuple(sum(bits[i * n + j] for j in range(n)) for i in range(m))
        gam = tuple(sum(bits[i * n + j] for i in range(m)) for j in range(n))
        counts[(rho, gam)] += 1
    return dict(counts)


def build_box_A(r: tuple[int, ...], c: tuple[int, ...], ell: int) -> set[tuple[tuple[int, ...], tuple[int, ...]]]:
    m, n = len(r), len(c)
    p = 1 << ell
    a_ranges = [range(max(0, ceil_div(r[i] - n * (p - 1), p)), r[i] // p + 1) for i in range(m)]
    b_ranges = [range(max(0, ceil_div(c[j] - m * (p - 1), p)), c[j] // p + 1) for j in range(n)]
    out = set()
    for a in itertools.product(*a_ranges):
        sa = sum(a)
        for b in itertools.product(*b_ranges):
            if sum(b) == sa:
                out.add((a, b))
    return out


def compatible_L(a: tuple[int, ...], b: tuple[int, ...]) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    m, n = len(a), len(b)
    rho_opts = [[x for x in range(min(a[i], n) + 1) if (x & 1) == (a[i] & 1)] for i in range(m)]
    gam_opts = [[y for y in range(min(b[j], m) + 1) if (y & 1) == (b[j] & 1)] for j in range(n)]
    out = []
    for rho in itertools.product(*rho_opts):
        sr = sum(rho)
        for gam in itertools.product(*gam_opts):
            if sum(gam) == sr:
                out.append((rho, gam))
    return out


def layer_dp_counts(r: tuple[int, ...], c: tuple[int, ...]) -> tuple[dict, dict, dict]:
    m, n = len(r), len(c)
    M = max(max(r), max(c))
    L_depth = M.bit_length()  # 1 + floor(log2 M) when M >= 1
    n01 = tabulate_n01(m, n)
    A = [build_box_A(r, c, ell) for ell in range(L_depth + 1)]
    assert A[0] == {(r, c)}
    assert A[L_depth] == {(tuple(0 for _ in range(m)), tuple(0 for _ in range(n)))}

    box_bound = (n ** m) * (m ** (n - 1))
    k_bound = ((n // 2 + 1) ** m) * ((m // 2 + 1) ** (n - 1))
    C = [dict() for _ in range(L_depth + 1)]
    C[L_depth][(tuple(0 for _ in range(m)), tuple(0 for _ in range(n)))] = 1

    box_transitions_checked = 0
    max_A_size = 0
    max_L_size = 0
    for ell in range(L_depth - 1, -1, -1):
        assert len(A[ell]) <= box_bound
        max_A_size = max(max_A_size, len(A[ell]))
        for a, b in A[ell]:
            Lset = compatible_L(a, b)
            assert len(Lset) <= k_bound
            max_L_size = max(max_L_size, len(Lset))
            total = 0
            for rho, gam in Lset:
                na = tuple((a[i] - rho[i]) // 2 for i in range(m))
                nb = tuple((b[j] - gam[j]) // 2 for j in range(n))
                assert (na, nb) in A[ell + 1], "Lemma lem:box failed!"
                box_transitions_checked += 1
                total += n01.get((rho, gam), 0) * C[ell + 1][(na, nb)]
            C[ell][(a, b)] = total

    stats = {
        "depth": L_depth,
        "max_A": max_A_size,
        "box_bound": box_bound,
        "max_L": max_L_size,
        "k_bound": k_bound,
        "box_transitions": box_transitions_checked,
    }
    return C[0], C[1], stats


def enumerate_tables(r: tuple[int, ...], c: tuple[int, ...]) -> list[tuple[tuple[int, ...], ...]]:
    """Direct brute-force enumeration of all m x n nonnegative integer tables with margins (r, c)."""
    m, n = len(r), len(c)
    out = []

    def rec_row(i: int, rem_c: list[int], rows_so_far: list[tuple[int, ...]]) -> None:
        if i == m - 1:
            if sum(rem_c) == r[i] and all(x >= 0 for x in rem_c):
                out.append(tuple(rows_so_far + [tuple(rem_c)]))
            return
        # Enumerate compositions of r[i] into n parts bounded by rem_c
        def rec_cell(j: int, rem_r: int, cur_row: list[int]) -> None:
            if j == n - 1:
                if 0 <= rem_r <= rem_c[j]:
                    nxt_c = [rem_c[k] - (cur_row[k] if k < n - 1 else rem_r) for k in range(n)]
                    rec_row(i + 1, nxt_c, rows_so_far + [tuple(cur_row + [rem_r])])
                return
            hi = min(rem_r, rem_c[j])
            for val in range(hi + 1):
                rec_cell(j + 1, rem_r - val, cur_row + [val])
        rec_cell(0, r[i], [])

    rec_row(0, list(c), [])
    return out


def verify_lem_inv_mid_column(r: tuple[int, ...], c: tuple[int, ...], tables: list, C1: dict) -> int:
    """Verify exact bit-by-bit conditional counts eq:n01sigma & eq:nsigma (Lemma lem:inv)
    along a full column-major decision path of the least-significant layer."""
    m, n = len(r), len(c)
    # Build backward table N^{(j)}_{01}(v; gam_j..gam_{n-1}) for j = 0..n
    N_back = [dict() for _ in range(n + 1)]
    N_back[n][(tuple(0 for _ in range(m)), ())] = 1
    for j in range(n - 1, -1, -1):
        # Collect all reachable binary fillings of columns j..n-1 directly from 2^{m*(n-j)}:
        # Better: exact recurrence from Section 3 (Backward):
        nxt = N_back[j + 1]
        cur = defaultdict(int)
        for (v_nxt, tail_g), cnt in nxt.items():
            for col_bits in itertools.product((0, 1), repeat=m):
                v = tuple(v_nxt[i] + col_bits[i] for i in range(m))
                gj = sum(col_bits)
                cur[(v, (gj,) + tail_g)] += cnt
        N_back[j] = dict(cur)

    # Build mid-column tables G_j and H^b_j via exact eq:n01sigma
    G = [dict() for _ in range(n)]
    H = [{0: dict(), 1: dict()} for _ in range(n)]
    for j in range(n):
        # Base i = m: G_j(m, v, 0; bar_gamma) = N^{(j+1)}_{01}(v; bar_gamma)
        for (v, bar_g), cnt in N_back[j + 1].items():
            G[j][(m, v, 0, bar_g)] = cnt
        for i in range(m - 1, -1, -1):
            # Gather all possible keys at i+1 and step backward
            keys_next = [(v, s, bar_g) for (ii, v, s, bar_g) in G[j] if ii == i + 1]
            # Candidate (v, s, bar_g) at row i arise by adding b in {0, 1} to v[i] and s
            cand_keys = set()
            for v, s, bar_g in keys_next:
                cand_keys.add((v, s, bar_g))
                v1 = list(v); v1[i] += 1
                cand_keys.add((tuple(v1), s + 1, bar_g))
            for v, s, bar_g in cand_keys:
                h0 = G[j].get((i + 1, v, s, bar_g), 0)
                if v[i] >= 1 and s >= 1:
                    vm = list(v); vm[i] -= 1
                    h1 = G[j].get((i + 1, tuple(vm), s - 1, bar_g), 0)
                else:
                    h1 = 0
                H[j][0][(i, v, s, bar_g)] = h0
                H[j][1][(i, v, s, bar_g)] = h1
                if h0 + h1 > 0:
                    G[j][(i, v, s, bar_g)] = h0 + h1

    # Walk column-major over a concrete table T0's LSB layer and verify eq:nsigma at EVERY cell!
    T0 = tables[0]
    Lset = compatible_L(r, c)
    decided: dict[tuple[int, int], int] = {}
    u = [0] * m
    w = [0] * n
    cell_checks = 0
    for j in range(n):
        for i in range(m):
            # Compute N_sigma, N_{sigma U 0}, N_{sigma U 1} via Lemma lem:inv (eq:nsigma)
            dp_tot = 0
            dp_b = [0, 0]
            for rho, gam in Lset:
                if any(rho[ii] < u[ii] for ii in range(m)):
                    continue
                if any(gam[l] != w[l] for l in range(j)):
                    continue
                if gam[j] < w[j]:
                    continue
                na = tuple((r[ii] - rho[ii]) // 2 for ii in range(m))
                nb = tuple((c[jj] - gam[jj]) // 2 for jj in range(n))
                cval = C1[(na, nb)]
                v_rem = tuple(rho[ii] - u[ii] for ii in range(m))
                s_rem = gam[j] - w[j]
                bar_g = gam[j + 1:]
                dp_tot += cval * G[j].get((i, v_rem, s_rem, bar_g), 0)
                dp_b[0] += cval * H[j][0].get((i, v_rem, s_rem, bar_g), 0)
                dp_b[1] += cval * H[j][1].get((i, v_rem, s_rem, bar_g), 0)
            # Compare against direct brute-force counts on `tables`:
            bf_tot = sum(1 for T in tables if all((T[ii][jj] & 1) == bit for (ii, jj), bit in decided.items()))
            bf_0 = sum(1 for T in tables if (T[i][j] & 1) == 0 and all((T[ii][jj] & 1) == bit for (ii, jj), bit in decided.items()))
            bf_1 = sum(1 for T in tables if (T[i][j] & 1) == 1 and all((T[ii][jj] & 1) == bit for (ii, jj), bit in decided.items()))
            assert dp_tot == bf_tot == dp_b[0] + dp_b[1]
            assert dp_b[0] == bf_0 and dp_b[1] == bf_1
            bit = T0[i][j] & 1
            decided[(i, j)] = bit
            u[i] += bit
            w[j] += bit
            cell_checks += 1
    return cell_checks


def main() -> None:
    this_file = pathlib.Path(__file__).resolve()
    floats, bad_imports, bad_calls = ast_audit(this_file)
    assert (floats, bad_imports, bad_calls) == (0, 0, 0), (floats, bad_imports, bad_calls)

    instances = [
        ("ex_2x2", (3, 2), (3, 2), {(0, 0)}),
        ("inst_2x3", (5, 4), (3, 3, 3), {(0, 0), (1, 2)}),
        ("inst_3x3", (4, 3, 3), (4, 3, 3), {(0, 1), (2, 2)}),
        ("inst_2x2_large", (15, 10), (12, 13), {(0, 1)}),
    ]
    results = {}
    total_cell_checks = 0
    for name, r, c, mask_O in instances:
        C0, C1, stats = layer_dp_counts(r, c)
        dp_count = C0[(r, c)]
        tables = enumerate_tables(r, c)
        assert dp_count == len(tables), f"{name}: DP {dp_count} != brute {len(tables)}"
        # Verify Corollary cor:parity
        m, n = len(r), len(c)
        n01_O = tabulate_n01(m, n, mask_O)
        sigma_dp = 0
        for rho, gam in compatible_L(r, c):
            na = tuple((r[i] - rho[i]) // 2 for i in range(m))
            nb = tuple((c[j] - gam[j]) // 2 for j in range(n))
            sigma_dp += n01_O.get((rho, gam), 0) * C1[(na, nb)]
        sigma_bf = sum(1 for T in tables if all((T[i][j] & 1) == 0 for i, j in mask_O))
        assert sigma_dp == sigma_bf
        if name == "ex_2x2":
            assert dp_count == 3 and sigma_dp == 1
        cell_checks = verify_lem_inv_mid_column(r, c, tables, C1)
        total_cell_checks += cell_checks
        results[name] = {
            "count": dp_count,
            "sigma_O": sigma_dp,
            "cell_checks": cell_checks,
            "box_transitions": stats["box_transitions"],
        }

    payload = {
        "paper": "arXiv:2612.00437",
        "authors": "Stephen DeSalvo",
        "ast_audit": [floats, bad_imports, bad_calls],
        "instances": results,
        "total_lem_inv_cell_checks": total_cell_checks,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print(f"AST_AUDIT: {floats}/{bad_imports}/{bad_calls}")
    for name, info in results.items():
        print(f"  {name}: |T|={info['count']}  Sigma(O)={info['sigma_O']}  lem_inv_cells={info['cell_checks']}  box_trans={info['box_transitions']}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
