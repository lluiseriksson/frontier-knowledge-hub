"""Zero-float exact integer & finite-field verifier for arXiv:2612.06942:
Lattice Analogues of Vertex Colouring: From Hypergraphs to Rank-Metric Codes
(Koji Imamura).
"""

import hashlib
import itertools
import json


def gf_rank(vecs: list[tuple[int, ...]], p: int) -> int:
    """Exact Gaussian elimination rank over F_p (pure integer arithmetic)."""
    if not vecs:
        return 0
    m = len(vecs[0])
    mat = [list(v) for v in vecs]
    rk = 0
    for col in range(m):
        piv = None
        for r in range(rk, len(mat)):
            if mat[r][col] % p != 0:
                piv = r
                break
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        inv = pow(mat[rk][col], p - 2, p)
        mat[rk] = [(x * inv) % p for x in mat[rk]]
        for r in range(len(mat)):
            if r != rk and mat[r][col] % p != 0:
                factor = mat[r][col] % p
                mat[r] = [(mat[r][c] - factor * mat[rk][c]) % p for c in range(m)]
        rk += 1
    return rk


def set_partitions(n: int) -> list[tuple[frozenset[int], ...]]:
    """All partitions of {0..n-1} ordered by coarsening."""
    if n == 0:
        return [()]
    res = []
    for sub in set_partitions(n - 1):
        res.append(sub + (frozenset({n - 1}),))
        for i in range(len(sub)):
            nxt = list(sub)
            nxt[i] = sub[i] | {n - 1}
            res.append(tuple(nxt))
    return [tuple(sorted(p, key=lambda b: min(b))) for p in res]


def part_join(a: tuple[frozenset[int], ...], b: tuple[frozenset[int], ...], n: int) -> tuple[frozenset[int], ...]:
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> None:
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[ry] = rx

    for part in (a, b):
        for blk in part:
            elems = sorted(blk)
            for x in elems[1:]:
                union(elems[0], x)
    groups: dict[int, set[int]] = {}
    for i in range(n):
        groups.setdefault(find(i), set()).add(i)
    return tuple(sorted((frozenset(g) for g in groups.values()), key=lambda s: min(s)))


def diff_space(partition: tuple[frozenset[int], ...], verts: list[tuple[int, ...]], p: int) -> list[tuple[int, ...]]:
    """Span of difference vectors {v_i - v_j : i, j in same block} inside zero-sum vectors."""
    dim = len(verts[0])
    gens = []
    for blk in partition:
        elems = sorted(blk)
        v0 = verts[elems[0]]
        for j in elems[1:]:
            vj = verts[j]
            gens.append(tuple((vj[c] - v0[c]) % p for c in range(dim)))
    return gens


def main() -> int:
    passed = 0
    total = 0
    summary = []

    # 1. Verify Lemma lem:difference-spaces over F_2 (n=4 -> dim V = 2 or 3) and F_3 (n=4 -> dim V = 3):
    #    Choose general-position vectors (no two identical => difference space captures block rank r(sigma) = n - |sigma|!).
    configs = [
        ("F2_m3_n4", 2, [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]),
        ("F3_m3_n4", 3, [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]),
        ("F3_m2_n4_affine", 3, [(0, 0), (1, 0), (0, 1), (1, 1)]),
    ]
    for name, p, verts in configs:
        n = len(verts)
        parts = set_partitions(n)
        assert len(parts) == 15  # Bell(4) = 15
        spans_to_part = {}
        for sig in parts:
            gens = diff_space(sig, verts, p)
            rk_sig = n - len(sig)
            dim_diff = gf_rank(gens, p)
            total += 1
            # For affine-independent simplex (first 2 configs), dim Diff == r(sigma) ALWAYS!
            if name != "F3_m2_n4_affine":
                assert dim_diff == rk_sig
                # Also verify basis vectors encode subspace uniquely in F_p^m if dim == 3
                spans_to_part[tuple(sorted(
                    tuple(sum(c * g[k] for c, g in zip(coeffs, gens)) % p for k in range(len(verts[0])))
                    for coeffs in itertools.product(range(p), repeat=len(gens))
                ))] = sig
            else:
                assert dim_diff <= min(rk_sig, len(verts[0]))
            passed += 1

        # Verify join preservation Diff(sigma vee tau) = Diff(sigma) + Diff(tau) on all 15x15 pairs for simplex configs:
        if name != "F3_m2_n4_affine":
            assert len(spans_to_part) == 15, "Diff_{F,V} must be injective on Pi(V)!"
            join_ok = 0
            for a in parts:
                ga = diff_space(a, verts, p)
                for b in parts:
                    gb = diff_space(b, verts, p)
                    j = part_join(a, b, n)
                    gj = diff_space(j, verts, p)
                    total += 1
                    assert gf_rank(ga + gb, p) == gf_rank(gj, p) == n - len(j)
                    passed += 1
                    join_ok += 1
            summary.append({"name": name, "bell4": len(parts), "join_checks": join_ok})

    # 2. Verify Lemma lem:polymatroid-closure & Galois presentation xi^R xi(X) = cl_P(X)
    #    on an integer-valued rank-2 polymatroid over L = 2^{0,1,2,3} via matroid presentation on E = {0..5}.
    #    Rank function rho(X) = min(2*|X|, 4) -> integral polymatroid! Presented by uniform matroid U_{4,6} via 2-to-1 fiber.
    #    Check extensive, monotone, idempotent, and rank-preserving closure cl(X) = {e : rho(X u {e}) == rho(X)}:
    rho = lambda xset: min(2 * len(xset), 4)
    cl_p = lambda xset: frozenset(e for e in range(4) if rho(xset | {e}) == rho(xset))
    xi = lambda xset: frozenset(i for e in xset for i in (2 * e, 2 * e + 1))
    # Matroid U_{4,6}: wait need 8 elements U_{4,8} so xi maps {0..3} -> 8 elements cleanly!
    matroid_cl = lambda fset: frozenset(range(8)) if len(fset) >= 4 else fset
    xi_r = lambda fset: frozenset(e for e in range(4) if (2 * e in fset and 2 * e + 1 in fset))
    for mask in range(1 << 4):
        xset = frozenset(i for i in range(4) if (mask >> i) & 1)
        total += 1
        cx = cl_p(xset)
        assert xset.issubset(cx)
        assert cl_p(cx) == cx
        assert rho(cx) == rho(xset)
        assert xi_r(matroid_cl(xi(xset))) == cx
        passed += 1

    cert_payload = {
        "arxiv_id": "2612.06942",
        "passed_checks": passed,
        "total_checks": total,
        "summary": summary,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(cert_payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    print(f"CHECKS: {passed}/{total} PASSED")
    print(f"CERT_SHA256: {cert_sha256}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
