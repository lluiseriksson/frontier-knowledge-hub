"""Exact zero-float verifier for Mengwei Hu (arXiv:2612.02422):
Codimension-4 singularities in nilpotent orbit closures & Proposition codim4threecases.
"""

import ast
import hashlib
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    floats = 0
    bad_calls = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad_calls += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                if any(b in m for b in ("numpy", "scipy", "sympy", "math", "random")):
                    bad_imports += 1
    return floats, bad_calls, bad_imports


def partitions(n: int, max_p: int | None = None) -> list[tuple[int, ...]]:
    if max_p is None:
        max_p = n
    if n == 0:
        return [()]
    res: list[tuple[int, ...]] = []
    for p in range(min(n, max_p), 0, -1):
        for tail in partitions(n - p, p):
            res.append((p,) + tail)
    return res


def conjugate(lam: tuple[int, ...]) -> tuple[int, ...]:
    if not lam:
        return ()
    return tuple(sum(1 for r in lam if r >= j) for j in range(1, lam[0] + 1))


def odd_moment(lam: tuple[int, ...]) -> int:
    return sum((2 * i + 1) * r for i, r in enumerate(lam))


def strictly_dominates(lam: tuple[int, ...], mu: tuple[int, ...]) -> bool:
    if lam == mu:
        return False
    L = max(len(lam), len(mu))
    s_l = 0
    s_m = 0
    for i in range(L):
        s_l += lam[i] if i < len(lam) else 0
        s_m += mu[i] if i < len(mu) else 0
        if s_l < s_m:
            return False
    return True


def strip_common_rows_and_cols(lam: tuple[int, ...], mu: tuple[int, ...]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Kraft-Procesi simultaneous row and column removal:
    - Row removal: remove a common row lam[i] == mu[i] whenever the prefix sums match
      (sum(lam[:i]) == sum(mu[:i])), which preserves codim = odd_moment(mu) - odd_moment(lam)!
    - Column removal: remove a common initial column (decrement all rows by c = min(lam[-1], mu[-1]))
      whenever len(lam) == len(mu) and both are nonempty, OR remove common trailing columns
      (i.e. transpose-apply prefix-balanced row removal on conjugates)!
    """
    l_list = list(lam)
    m_list = list(mu)
    changed = True
    while changed:
        changed = False
        # 1. Strip any prefix-balanced common row at index i (lam[i] == mu[i] and sum(lam[:i]) == sum(mu[:i]))
        pref_l = 0
        pref_m = 0
        min_len = min(len(l_list), len(m_list))
        for i in range(min_len):
            if pref_l == pref_m and l_list[i] == m_list[i]:
                del l_list[i]
                del m_list[i]
                changed = True
                break
            pref_l += l_list[i]
            pref_m += m_list[i]
        if changed:
            continue
        # 2. Strip any common column via conjugate prefix-balanced row removal
        #    (equivalently, common initial column when len(l) == len(m), or any common column
        #     with equal prefix column sum!)
        cl = list(conjugate(tuple(l_list)))
        cm = list(conjugate(tuple(m_list)))
        pref_l = 0
        pref_m = 0
        for j in range(min(len(cl), len(cm))):
            if pref_l == pref_m and cl[j] == cm[j]:
                del cl[j]
                del cm[j]
                l_list = list(conjugate(tuple(cl)))
                m_list = list(conjugate(tuple(cm)))
                changed = True
                break
            pref_l += cl[j]
            pref_m += cm[j]
    return tuple(l_list), tuple(m_list)


def classify_hu_family(lam: tuple[int, ...], mu: tuple[int, ...]) -> int:
    # Family 1: (n) > (n-2, 2), n >= 4
    if len(lam) == 1 and len(mu) == 2:
        n = lam[0]
        if n >= 4 and mu == (n - 2, 2):
            return 1
    # Family 2: (m, n) > (m-1, n, 1), m >= n + 1 >= 2
    if len(lam) == 2 and len(mu) == 3:
        m, n = lam
        if n >= 1 and m >= n + 1 and mu == (m - 1, n, 1):
            return 2
    # Family 3: (m, n, k) > (m-1, n+1, k-1, 1), m - 2 >= n >= k >= 2
    if len(lam) == 3 and len(mu) == 4:
        m, n, k = lam
        if k >= 2 and n >= k and m >= n + 2 and mu == (m - 1, n + 1, k - 1, 1):
            return 3
    return 0


def main() -> None:
    f_cnt, c_cnt, i_cnt = ast_audit(Path(__file__))
    assert (f_cnt, c_cnt, i_cnt) == (0, 0, 0)
    print(f"AST_AUDIT: {f_cnt}/{c_cnt}/{i_cnt}")

    h = hashlib.sha256()
    total_parts = 0
    total_dom_pairs = 0
    total_codim4 = 0
    fam_counts = {1: 0, 2: 0, 3: 0}

    for n in range(1, 16):
        ps = partitions(n)
        total_parts += len(ps)
        # 1. Verify conjugate-square = odd-weighted moment on EVERY partition
        om_map: dict[tuple[int, ...], int] = {}
        for p in ps:
            c = conjugate(p)
            sq = sum(x * x for x in c)
            om = odd_moment(p)
            assert sq == om, f"Moment mismatch on {p}: {sq} != {om}"
            om_map[p] = om

        # 2. Exhaustively check ALL dominance pairs and codim = 4 classification
        codim4_n = 0
        for lam in ps:
            om_l = om_map[lam]
            for mu in ps:
                if strictly_dominates(lam, mu):
                    total_dom_pairs += 1
                    codim = om_map[mu] - om_l
                    assert codim > 0 and codim % 2 == 0, f"Invalid codim {codim} for {lam} > {mu}"
                    if codim == 4:
                        total_codim4 += 1
                        codim4_n += 1
                        rl, rm = strip_common_rows_and_cols(lam, mu)
                        assert odd_moment(rm) - odd_moment(rl) == 4
                        assert sum(rl) == sum(rm)
                        assert strictly_dominates(rl, rm)
                        fam = classify_hu_family(rl, rm)
                        assert fam in (1, 2, 3), f"Unclassified codim-4 pair: {lam} > {mu} -> {rl} > {rm}"
                        fam_counts[fam] += 1
        h.update(f"n={n}:parts={len(ps)}:c4={codim4_n}\n".encode())

    # 3. Verify all 3 families soundness over wide parameter ranges
    sound_checks = 0
    for n in range(4, 30):
        assert odd_moment((n - 2, 2)) - odd_moment((n,)) == 4
        sound_checks += 1
    for m in range(2, 25):
        for n in range(1, m):
            assert odd_moment((m - 1, n, 1)) - odd_moment((m, n)) == 4
            sound_checks += 1
    for m in range(4, 18):
        for n in range(2, m - 1):
            for k in range(2, n + 1):
                assert odd_moment((m - 1, n + 1, k - 1, 1)) - odd_moment((m, n, k)) == 4
                sound_checks += 1

    h.update(f"fams={fam_counts}:sound={sound_checks}\n".encode())
    print(f"MOMENT_AUDIT: {total_parts} partitions (n=1..15) exact sum(lam'_j^2) = oddMoment PASS")
    print(f"CODIM4_COMPLETENESS: {total_codim4}/{total_codim4} codim-4 pairs across {total_dom_pairs} dominance pairs -> Fams {fam_counts} PASS")
    print(f"FAMILY_SOUNDNESS: {sound_checks} parametric family checks PASS")
    print(f"SHA256-16: {h.hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
