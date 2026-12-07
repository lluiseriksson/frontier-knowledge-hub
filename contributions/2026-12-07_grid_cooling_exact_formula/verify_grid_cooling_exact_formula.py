#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.06458 (Exact cooling number of grids)."""

import hashlib
import json


def tri(j: int) -> int:
    return j * (j + 1) // 2


def rho(s: int) -> int:
    if s <= 0:
        return 0
    j = 1
    while tri(j) < s:
        j += 1
    return j


def simplicial_boundary_size(m: int, n: int, s: int) -> int:
    """Compute exact external vertex boundary |d I_s| in grid G(m, n) = P_m x P_n."""
    # Simplicial order: by diagonal t = i + j ascending, then i descending (Fig fig:partialdiagonal)
    order = []
    for t in range(m + n - 1):
        for i in range(m - 1, -1, -1):
            j = t - i
            if 0 <= j < n:
                order.append((i, j))
    seg = set(order[:s])
    bd = set()
    for i, j in seg:
        for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= ni < m and 0 <= nj < n and (ni, nj) not in seg:
                bd.add((ni, nj))
    return len(bd)


def main() -> None:
    # 1. Verify Lemma lem:rectangleprofile on G(5, 6) for ALL 1 <= s < 30
    m, n = 5, 6
    for s in range(1, m * n):
        got = simplicial_boundary_size(m, n, s)
        pred = min(m, rho(s) + 1, rho(m * n - s))
        assert got == pred, f"Profile mismatch at s={s}: {got} != {pred}"

    # 2. Verify recurrences u_j, v_j and D_5 = 17 (lines 247-251)
    T_m2 = tri(m - 2)  # T_3 = 6
    T_m1 = tri(m - 1)  # T_4 = 10
    u = [1]
    while u[-1] <= T_m2:
        u.append(u[-1] + rho(u[-1]) + 2)
    a = len(u)
    assert a == 3 and u == [1, 4, 9]

    v = [1]
    while True:
        nxt = v[-1] + rho(v[-1] + 1) + 2
        if nxt > T_m1:
            break
        v.append(nxt)
    b = len(v)
    assert b == 3 and v == [1, 5, 10]

    D_5 = (m + 1) * (a + b) - u[-1] - v[-1]
    assert D_5 == 17

    # 3. Verify Thm thm:rectexact formula against explicit simplicial round simulation on P_5 x P_6 and P_6 x P_6
    def simulate_simplicial_cooling(mm: int, nn: int) -> int:
        total = mm * nn
        cooled = 0
        rounds = 0
        while cooled < total:
            rounds += 1
            if cooled > 0:
                cooled += min(total - cooled, min(mm, rho(cooled) + 1, rho(total - cooled)))
            if cooled < total:
                cooled += 1
        return rounds

    cl_5_6 = simulate_simplicial_cooling(5, 6)
    assert cl_5_6 == (5 * 6 + D_5) // (5 + 1) == 7

    # For m = 6: compute D_6
    u6 = [1]
    while u6[-1] <= tri(4):
        u6.append(u6[-1] + rho(u6[-1]) + 2)
    v6 = [1]
    while True:
        nxt = v6[-1] + rho(v6[-1] + 1) + 2
        if nxt > tri(5):
            break
        v6.append(nxt)
    D_6 = 7 * (len(u6) + len(v6)) - u6[-1] - v6[-1]
    cl_6_6 = simulate_simplicial_cooling(6, 6)
    assert cl_6_6 == (36 + D_6) // 7 == 8  # Fig fig:coolingsix: 8 rounds on 6x6!

    witness = {
        "arxiv_id": "2612.06458",
        "g56_all_29_profiles_ok": True,
        "u_seq_m5": u,
        "v_seq_m5": v,
        "D_5": D_5,
        "cl_5_6": cl_5_6,
        "D_6": D_6,
        "cl_6_6": cl_6_6,
    }
    cert = hashlib.sha256(json.dumps(witness, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(witness, sort_keys=True))
    print(f"CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
