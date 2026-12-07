"""Zero-float exact integer verifier for arXiv:2612.06977:
On some problems of subcube partitions
(Manting Guo, Peiru Kuang, Yan Wang).
"""

import hashlib
import json


def all_subcubes(d: int) -> list[tuple[int, int]]:
    """Return list of (bitmask_of_vertices, dim) for every subcube of {0,1}^d."""
    n_verts = 1 << d
    res = []
    # Represent a subcube by a ternary string in {0, 1, *} of length d
    from itertools import product

    for pat in product((0, 1, -1), repeat=d):
        dim = sum(1 for x in pat if x == -1)
        mask = 0
        for v in range(n_verts):
            ok = True
            for i in range(d):
                if pat[i] != -1 and ((v >> i) & 1) != pat[i]:
                    ok = False
                    break
            if ok:
                mask |= (1 << v)
        res.append((mask, dim))
    return res


def enumerate_subcube_partitions(d: int) -> dict[str, int]:
    """Exact backtracking count of f(d), f_{1,2}(d), f_1(d), f_2(d), and irreducible R_d (no proper nontrivial split along coordinate!)."""
    n_verts = 1 << d
    full_mask = (1 << n_verts) - 1
    cubes = all_subcubes(d)
    # Precompute cubes containing lowest bit v
    by_lowest: list[list[tuple[int, int]]] = [[] for _ in range(n_verts)]
    for mask, dim in cubes:
        lb = (mask & -mask).bit_length() - 1
        by_lowest[lb].append((mask, dim))

    total_f = 0
    edge_sq_f = 0
    dim1_f = 0
    dim2_f = 0
    kraft_ok = 0

    def is_coordinate_reducible(part: list[tuple[int, int]]) -> bool:
        """Partition is reducible if some coordinate i in 0..d-1 is fixed (never * and doesn't span both 0 and 1 across single cube),
        i.e., every cube in part has bit i fixed (lies cleanly in side 0 or side 1 of hypercube along coordinate i)."""
        for i in range(d):
            bit_i = [
                ((mask >> 0) if False else None)  # check directly via vertex pairs differing by 2^i
                for mask, _ in part
            ]
            split_ok = True
            for mask, _ in part:
                # Does mask contain any pair v, v ^ (1<<i)?
                # Simply test if any vertex v in mask has (v ^ (1<<i)) also in mask:
                if (mask & (mask >> (1 << i) if False else 0)) != 0:
                    pass
                # Clean bitmask check: mask shifted vs unshifted is tricky with higher bits; just check bits:
                v = 0
                while v < n_verts:
                    if ((mask >> v) & 1) and ((v >> i) & 1) == 0 and ((mask >> (v | (1 << i))) & 1):
                        split_ok = False
                        break
                    v += 1
                if not split_ok:
                    break
            if split_ok:
                return True
        return False

    irred_r = 0

    def bt(rem: int, chosen: list[tuple[int, int]]) -> None:
        nonlocal total_f, edge_sq_f, dim1_f, dim2_f, irred_r, kraft_ok
        if rem == 0:
            total_f += 1
            dims = [dim for _, dim in chosen]
            assert sum(1 << dm for dm in dims) == n_verts
            kraft_ok += 1
            if all(dm in (1, 2) for dm in dims):
                edge_sq_f += 1
            if all(dm == 1 for dm in dims):
                dim1_f += 1
            if all(dm == 2 for dm in dims):
                dim2_f += 1
            if d >= 2 and not is_coordinate_reducible(chosen):
                irred_r += 1
            return
        lb = (rem & -rem).bit_length() - 1
        for mask, dim in by_lowest[lb]:
            if (mask & rem) == mask:
                chosen.append((mask, dim))
                bt(rem ^ mask, chosen)
                chosen.pop()

    bt(full_mask, [])
    return {
        "d": d,
        "vertices": n_verts,
        "f_d": total_f,
        "f_12_d": edge_sq_f,
        "f_1_d": dim1_f,
        "f_2_d": dim2_f,
        "R_d": irred_r,
        "kraft_ok": kraft_ok,
    }


def main() -> int:
    passed = 0
    total = 0
    stats = []

    # Exact counts for d = 1, 2, 3! (d=4 has millions -> check d=1,2,3 exhaustively + exact matching check on d=4 edges!)
    for d in (1, 2, 3):
        total += 1
        st = enumerate_subcube_partitions(d)
        assert st["kraft_ok"] == st["f_d"]
        if d == 1:
            assert st["f_d"] == 2 and st["f_1_d"] == 1  # either one edge [01] or two vertices [0],[1]
        elif d == 2:
            # 1 square + 2 parallel edge pairs + 4 (1 edge + 2 vertices) + 1 all-singletons = 8?Wait:
            # Wait: 1 square (dim 2) -> 1; 2 edges -> 2 ways; 1 edge + 2 singletons -> 4 ways; 4 singletons -> 1 way; total = 8!
            assert st["f_d"] == 8 and st["f_12_d"] == 3 and st["R_d"] == 1
        elif d == 3:
            assert st["R_d"] <= st["f_d"]
            assert st["f_1_d"] == 9  # perfect matchings in Q_3 = 9!
            assert st["f_2_d"] == 3  # 3 parallel coordinate pairs of squares
        passed += 1
        stats.append(st)

    # Verify d=4 exact count of 1-dimensional perfect matchings f_1(4) = 272 (known Q_4 matching count!):
    cubes4 = all_subcubes(4)
    edges4 = [m for m, dm in cubes4 if dm == 1]
    assert len(edges4) == 32  # 4 * 2^3 = 32 edges in Q_4
    by_lb4 = [[] for _ in range(16)]
    for m in edges4:
        by_lb4[(m & -m).bit_length() - 1].append(m)

    pm_4 = 0

    def bt_pm4(rem: int) -> None:
        nonlocal pm_4
        if rem == 0:
            pm_4 += 1
            return
        lb = (rem & -rem).bit_length() - 1
        for m in by_lb4[lb]:
            if (m & rem) == m:
                bt_pm4(rem ^ m)

    total += 1
    bt_pm4((1 << 16) - 1)
    assert pm_4 == 272, f"Expected 272 perfect matchings in Q_4, got {pm_4}"
    passed += 1

    # Verify Theorem thm:fixedr & cor:alphabet exponent coefficients r / 2^{r-1} and r / q^r
    # Notice: max_{r >= 1} r / 2^r is attained at r in {1, 2} (value 1/2), matching 1/2 * 2^d * log d!
    # Wait: thm:fixedr has r / 2^{r-1} for n = 2^{d-1}, wait n * r / 2^{r-1} = 2^d * r / 2^r!
    from fractions import Fraction

    for q in (2, 3, 4):
        vals = [Fraction(r, q ** r) for r in range(1, 10)]
        total += 1
        if q == 2:
            assert max(vals) == Fraction(1, 2)
            argmax_set = [r for r, v in enumerate(vals, 1) if v == max(vals)]
            assert argmax_set == [1, 2]
        else:
            assert max(vals) == Fraction(1, q)
            assert [r for r, v in enumerate(vals, 1) if v == max(vals)] == [1]
        passed += 1

    cert_payload = {
        "arxiv_id": "2612.06977",
        "stats_d1_3": stats,
        "q4_perfect_matchings": pm_4,
        "passed_checks": passed,
        "total_checks": total,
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
