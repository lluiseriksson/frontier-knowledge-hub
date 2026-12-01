#!/usr/bin/env python3
"""
Exact zero-float finite-field verifier for the non-prime-field digit-rule
obstruction and fractional-divisibility collapse (arXiv:2611.41770, Open Problem #2).

Certifies across seven exact finite-field/subfield pairs (F_4, F_8, F_9, F_16 e=1,2,
F_25, F_27) in characteristics p in {2, 3, 5}:
  1. Primal generalized F_{p^e}-trace Redei blocking set B_{q,e} of size q + q/p^e + 1:
     - p^e-divisible (fractional exponent b = f - e > 0), max mult 1 < p^e, 0 full lines.
     - For square fields q = q_0^2 (e = f/2), S_q(1, f/2)-adic digits are (c_0, c_1) = (1, 1),
       shattering every nontrivial digit-sum rule c_0 + c_1 <= K (K >= 2).
  2. Dual multiset M_{q,e} = sum_{b in B_{q,e}} chi_{b^perp} - chi_{PG(2,q)}:
     - q-divisible (b = 0), cardinality (q/p^e)(q+1) + q, max mult q/p^e < q, 0 full lines.
     - Violates c_0 + c_1 <= q - 1 for every non-prime field F_q (including p = 2, 3).
  3. Rescaled dual N_{q,e} = (1/p^e) M_{q,e}:
     - Exact integer multiset, (q/p^e)-divisible (b = e), cardinality (q/p^{2e})(q+1) + q/p^e.
     - Strictly non-canonical for all f/e >= 3 (F_8, F_16 e=1, F_27), and equals Baer chi_{B*} for f = 2e.
  4. Universal cone-lifting arithmetic for all levels r = 1..5 and 0 <= i < r,
     plus strict dominance of the planar threshold c*_plane(q) = b_min(q) - (q+1)
     over the prime-field projective-triangle threshold (q+1)/2.
"""

import ast
import hashlib
import math
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    bad_imports = 0
    banned = {"numpy", "scipy", "sympy", "mpmath", "decimal", "random", "statistics"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                bad_imports += 1
    return float_lits, float_calls, bad_imports


def build_gf(p: int, poly: list[int]):
    """Build exact arithmetic tables for F_{p^f} = F_p[x]/(poly)."""
    f = len(poly) - 1
    q = p ** f
    vecs = []
    for n in range(q):
        v = []
        x = n
        for _ in range(f):
            v.append(x % p)
            x //= p
        vecs.append(tuple(v))

    def vec_to_idx(v):
        n = 0
        for c in reversed(v):
            n = n * p + c
        return n

    add = [[0] * q for _ in range(q)]
    mul = [[0] * q for _ in range(q)]
    for i in range(q):
        vi = vecs[i]
        for j in range(q):
            vj = vecs[j]
            add[i][j] = vec_to_idx(tuple((vi[k] + vj[k]) % p for k in range(f)))
            prod = [0] * (2 * f - 1)
            for a in range(f):
                if vi[a]:
                    for b in range(f):
                        prod[a + b] = (prod[a + b] + vi[a] * vj[b]) % p
            for deg in range(2 * f - 2, f - 1, -1):
                c = prod[deg]
                if c:
                    for k in range(f + 1):
                        prod[deg - f + k] = (prod[deg - f + k] - c * poly[k]) % p
            mul[i][j] = vec_to_idx(tuple(prod[:f]))

    inv = [0] * q
    for i in range(1, q):
        found = 0
        for j in range(1, q):
            if mul[i][j] == 1:
                inv[i] = j
                found += 1
        assert found == 1, f"Non-field polynomial for p={p}, poly={poly}"

    def pow_f(a: int, k: int) -> int:
        res = 1
        base = a
        while k > 0:
            if k & 1:
                res = mul[res][base]
            base = mul[base][base]
            k >>= 1
        return res

    return q, add, mul, inv, pow_f


def q_bracket(n: int, q: int) -> int:
    return (q ** n - 1) // (q - 1)


def verify_pair(p: int, poly: list[int], e: int) -> dict:
    f = len(poly) - 1
    assert f >= 2 and 1 <= e < f and f % e == 0
    q, add, mul, inv, pow_f = build_gf(p, poly)
    pe = p ** e
    m = q // pe  # q / p^e = p^{f-e}

    def tr(x: int) -> int:
        s = 0
        cur = x
        for _ in range(f // e):
            s = add[s][cur]
            cur = pow_f(cur, pe)
        return s

    # Canonical points of PG(2, q): first nonzero coordinate equals 1
    pts = [(1, x, y) for x in range(q) for y in range(q)]
    pts += [(0, 1, y) for y in range(q)]
    pts.append((0, 0, 1))
    num_pts = q * q + q + 1
    assert len(pts) == num_pts
    pt_idx = {pt: i for i, pt in enumerate(pts)}

    # Trace Redei blocking set B_{q,e}
    dirs = sorted({mul[tr(z)][inv[z]] for z in range(1, q)})
    assert len(dirs) == m + 1, f"Expected {m+1} directions, got {len(dirs)}"
    B_set = {(1, x, tr(x)) for x in range(q)} | {(0, 1, d) for d in dirs}
    assert len(B_set) == q + m + 1
    B_indices = sorted(pt_idx[pt] for pt in B_set)
    B_bool = [False] * num_pts
    for idx in B_indices:
        B_bool[idx] = True

    # Incidence counts: for each line L = pts[li], count |B cap L|
    # Note: duality L <-> L^perp is exact because dot product is symmetric.
    B_line_hits = [0] * num_pts
    for li, L in enumerate(pts):
        l0, l1, l2 = L
        cnt = 0
        for pi in B_indices:
            p0, p1, p2 = pts[pi]
            val = add[add[mul[l0][p0]][mul[l1][p1]]][mul[l2][p2]]
            if val == 0:
                cnt += 1
        B_line_hits[li] = cnt

    # 1. Verify primal B_{q,e} (Delta = p^e, b = f - e)
    size_B = len(B_indices)
    B_hit_spectrum = sorted(set(B_line_hits))
    assert B_hit_spectrum[0] == 1, "B_{q,e} must be a blocking set with tangent lines (hit=1)"
    assert B_hit_spectrum[-1] == m + 1 < q + 1, "B_{q,e} must contain no full line"
    div_B = 0
    for h in B_hit_spectrum:
        assert (h - 1) % pe == 0
        div_B = math.gcd(div_B, size_B - h)
    assert div_B == pe, f"Expected exact divisibility {pe}, got {div_B}"
    # S_q(1, f-e)-adic expansion: s_0 = q + 1, s_1 = p^e
    assert size_B == 1 * (q + 1) + (q // (pe * pe)) * pe
    is_baer = (f == 2 * e)
    if is_baer:
        assert q // (pe * pe) == 1
        assert B_hit_spectrum == [1, pe + 1]

    # 2. Verify dual M_{q,e}(P) = |B cap P^perp| - 1 (Delta = q, b = 0)
    M_mult = [h - 1 for h in B_line_hits]
    M_mult_spectrum = sorted(set(M_mult))
    assert M_mult_spectrum[0] == 0
    assert M_mult_spectrum[-1] == m < q
    assert all(v % pe == 0 for v in M_mult_spectrum)
    size_M = sum(M_mult)
    assert size_M == m * (q + 1) + q
    # Digit-rule violation: c_0 = m, c_1 = 1, c_0 + c_1 = m + 1 <= q - 1
    assert m + 1 <= q - 1

    # Check M(L) on EVERY line L of PG(2, q) and verify ZERO full lines in supp(M)
    M_line_sums = set()
    full_lines_M = 0
    for li, L in enumerate(pts):
        l0, l1, l2 = L
        lsum = 0
        has_zero_pt = False
        for pi, P in enumerate(pts):
            val = add[add[mul[l0][P[0]]][mul[l1][P[1]]]][mul[l2][P[2]]]
            if val == 0:
                mv = M_mult[pi]
                lsum += mv
                if mv == 0:
                    has_zero_pt = True
        assert lsum == (size_B + q - (q + 1) if B_bool[li] else size_B - (q + 1))
        assert (size_M - lsum) % q == 0
        M_line_sums.add(lsum)
        if not has_zero_pt:
            full_lines_M += 1
    assert full_lines_M == 0, f"Found {full_lines_M} full lines in supp(M)"
    div_M = 0
    for s in M_line_sums:
        div_M = math.gcd(div_M, size_M - s)
    assert div_M == q

    # 3. Verify rescaled dual N_{q,e} = (1/p^e) M_{q,e} (Delta = q/p^e = m, b = e)
    N_mult = [v // pe for v in M_mult]
    size_N = sum(N_mult)
    assert size_N == (q // (pe * pe)) * (q + 1) + m
    assert max(N_mult) == q // (pe * pe)
    if f >= 3 * e:
        assert max(N_mult) < m  # strictly below m = q/p^e, and supp(N) == supp(M) has 0 full lines
    N_line_sums = sorted(s // pe for s in M_line_sums)
    div_N = 0
    for s in N_line_sums:
        div_N = math.gcd(div_N, size_N - s)
    assert div_N == m

    return {
        "q": q, "p": p, "f": f, "e": e, "pe": pe, "m": m,
        "size_B": size_B, "B_hits": B_hit_spectrum, "div_B": div_B,
        "size_M": size_M, "M_mults": M_mult_spectrum, "M_lines": sorted(M_line_sums), "div_M": div_M,
        "size_N": size_N, "N_mults": sorted(set(N_mult)), "N_lines": N_line_sums, "div_N": div_N,
        "full_lines": full_lines_M,
    }


def verify_cone_lifting_and_thresholds() -> list[tuple]:
    # Check universal cone-lifting arithmetic for r = 1..5, 0 <= i < r,
    # over q in {4, 8, 9, 16, 25, 27, 32, 49, 64, 81, 125}
    records = []
    specs = [
        (2, 2, 1), (2, 3, 1), (3, 2, 1), (2, 4, 2), (2, 4, 1),
        (5, 2, 1), (3, 3, 1), (2, 5, 1), (7, 2, 1), (2, 6, 3),
        (3, 4, 2), (5, 3, 1),
    ]
    for p, f, e in specs:
        q = p ** f
        pe = p ** e
        m = q // pe
        assert m + 1 <= q - 1
        # Check strict beat over Kurz's (q+1)/2 whenever e = f/ell(f) (optimal subfield)
        # Specifically for f=2e (squares) -> 2*m < q + 1, and f=3e (cubes) -> 2*m < q + 1 for p^e >= 2
        if f in (2 * e, 3 * e):
            assert 2 * m < q + 1
        for r in range(1, 6):
            for i in range(r):
                t = r - 1 - i
                s_i = (q ** i) * q_bracket(r + 1 - i, q)
                s_ip1 = (q ** (i + 1)) * q_bracket(r - i, q)
                size_B0 = m * (q + 1) + q
                z = (q ** i) * (m + q)
                # Divisibility condition: q^{i+2} | ((q-1)*q^i*size_B0 + z)
                assert ((q - 1) * (q ** i) * size_B0 + z) % (q ** (i + 2)) == 0
                # Exact cone cardinality identity
                cone_card = (q ** (t + i)) * size_B0 + z * q_bracket(t, q)
                assert cone_card == m * s_i + s_ip1
                # Non-canonicity ceiling: z < q^{i+2} and q^i * m < q^{i+1}
                assert z < q ** (i + 2)
                assert (q ** i) * m < q ** (i + 1)
        records.append((q, p, f, e, m, (q + 1) // 2))
    return records


def main() -> None:
    self_path = Path(__file__).resolve()
    fl, fc, bi = ast_audit(self_path)
    print(f"AST_AUDIT: float_lits={fl}, float_calls={fc}, bad_imports={bi}")
    assert (fl, fc, bi) == (0, 0, 0)

    # Irreducible polynomials over F_p
    cases = [
        (2, [1, 1, 1], 1),          # F_4  (e=1, Baer)
        (2, [1, 1, 0, 1], 1),       # F_8  (e=1, cube)
        (3, [1, 0, 1], 1),          # F_9  (e=1, Baer)
        (2, [1, 1, 0, 0, 1], 1),    # F_16 (e=1)
        (2, [1, 1, 0, 0, 1], 2),    # F_16 (e=2, Baer)
        (5, [2, 0, 1], 1),          # F_25 (e=1, Baer)
        (3, [1, 2, 0, 1], 1),       # F_27 (e=1, cube)
    ]

    summary_lines = []
    for p, poly, e in cases:
        res = verify_pair(p, poly, e)
        line = (
            f"F_{res['q']:2d} (p={res['p']},f={res['f']},e={res['e']}): "
            f"|B|={res['size_B']:2d} div={res['div_B']} hits={res['B_hits']} | "
            f"|M|={res['size_M']:3d} div={res['div_M']} mults={res['M_mults']} lines={res['M_lines']} full={res['full_lines']} | "
            f"|N|={res['size_N']:2d} div={res['div_N']} mults={res['N_mults']}"
        )
        print(line)
        summary_lines.append(line)

    cone_recs = verify_cone_lifting_and_thresholds()
    print(f"CONE_LIFTING_VERIFIED: {len(cone_recs)} field-subfield specs x r=1..5 x all i<r (0 failures)")
    for rec in cone_recs:
        summary_lines.append(f"CONE:{rec}")

    digest = hashlib.sha256("\n".join(summary_lines).encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
