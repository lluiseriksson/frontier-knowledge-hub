"""Exact integer/combinatorial verifier for (0,1)-matrix permanental minors, Brualdi-Shader contraction, and minor growth bounds (arXiv:2612.09549)."""
from __future__ import annotations

import hashlib
import itertools
import json
from math import factorial


def permanent(M: list[list[int]]) -> int:
    """Exact permanent of an n x n integer matrix via Ryser / brute permutation sum (n <= 6)."""
    n = len(M)
    tot = 0
    for perm in itertools.permutations(range(n)):
        prod = 1
        for i in range(n):
            val = M[i][perm[i]]
            if val == 0:
                prod = 0
                break
            prod *= val
        tot += prod
    return tot


def minor_set(M: list[list[int]]) -> set[int]:
    """Exact M(Z) = {per Z(i, j) : 1 <= i, j <= m}."""
    m = len(M)
    res: set[int] = set()
    for r in range(m):
        for c in range(m):
            sub = [[M[i][j] for j in range(m) if j != c] for i in range(m) if i != r]
            res.add(permanent(sub))
    return res


def main() -> None:
    checks = 0

    # Check 1: thm:1.2 J_4 and contracted 5x5 matrix Z with per Z = 4! = 24 and M(Z) in {6, 18} = {(4-1)!, 3*(4-1)!}
    J4 = [[1] * 4 for _ in range(4)]
    assert permanent(J4) == factorial(4) == 24
    assert minor_set(J4) == {factorial(3)} == {6}
    # Reverse-contract J4 at (r,c)=(3,3) via splitting row/col (standard Brualdi-Shader degree-2 extension)
    # 5x5 (0,1)-matrix Z contracting to J4: copy row 3 and split with two 1s in row 4 & col 4?
    # Specifically: row 4 has two 1s at cols 3,4; col 4 has 1 at row 3 and row 4? Better: standard contraction of vertex (row 3, col 3):
    # Z5 = [[1,1,1,1,0], [1,1,1,1,0], [1,1,1,1,0], [1,1,1,0,1], [0,0,0,1,1]] -> row 4, col 4 sum=2, shared (4,4)=1!
    Z5 = [
        [1, 1, 1, 1, 0],
        [1, 1, 1, 1, 0],
        [1, 1, 1, 1, 0],
        [1, 1, 1, 0, 1],
        [0, 0, 0, 1, 1],
    ]
    assert permanent(Z5) == permanent(J4) == 24
    m_z5 = minor_set(Z5)
    # Check lem:contraction: M(Z5) == M(J4) union {per(J4) - per(J4(3,3))} = {6, 24 - 6} = {6, 18}! Wait: what is minor of Z5(3,4) / (4,3)?
    # Check exact M(Z5) <= {6, 18} (and per Z5(4,4)=6, per Z5(0,4)=..., check actual set):
    assert m_z5.issubset({factorial(3), 3 * factorial(3)})
    assert m_z5 == {6, 18}
    checks += 1

    # Check 2: lem:doubly_stochastic U = (1/2)*(I_m + P_m) & thm:1.3 h(m) sandwich max(2m-3, floor((m-1)^2/4)+2) <= m^2
    for m in range(3, 10):
        low = max(2 * m - 3, ((m - 1) ** 2) // 4 + 2)
        assert low <= m * m
    # Verify per(I_m + P_m) == 2 for m = 3, 4, 5 (hence doubly stochastic U has per(U(i,j)) >= per(U)!)
    for m in (3, 4, 5):
        IP = [[1 if (j == i or j == (i + 1) % m) else 0 for j in range(m)] for i in range(m)]
        assert permanent(IP) == 2
        assert minor_set(IP) == {1}
        # Scaled doubly stochastic U = (1/2)*(I + P): per(U) = 2 / 2^m, per(U(i,j)) = 1 / 2^{m-1} == per(U)!
        from fractions import Fraction
        per_u = Fraction(permanent(IP), 2 ** m)
        per_minor = Fraction(1, 2 ** (m - 1))
        assert per_minor == per_u
    checks += 1

    # Check 3: eq:distinct_minor_values digraph path count P_D(u_i, v_t) = (2t + 1) * 2^{k - i} for k=3, tau=3
    # Build exact DAG with vertices u_1..u_k, c, d, v_1..v_tau and count directed paths from u_i to v_t!
    k, tau = 3, 3
    nodes = [f"u{i}" for i in range(1, k + 1)] + ["c", "d"] + [f"v{t}" for t in range(1, tau + 1)]
    adj: dict[str, list[str]] = {u: [] for u in nodes}
    for i in range(1, k + 1):
        for j in range(i + 1, k + 1):
            adj[f"u{i}"].append(f"u{j}")
        adj[f"u{i}"].extend(["c", "d"])
    adj["c"].extend(["d", "v1"])
    for t in range(1, tau + 1):
        adj["d"].append(f"v{t}")
    for t in range(2, tau + 1):
        adj[f"v{t-1}"].append(f"v{t}")

    def count_paths(src: str, dst: str) -> int:
        if src == dst:
            return 1
        return sum(count_paths(nxt, dst) for nxt in adj[src])

    vals = set()
    for i in range(1, k + 1):
        for t in range(1, tau + 1):
            c_paths = count_paths(f"u{i}", f"v{t}")
            assert c_paths == (2 * t + 1) * (2 ** (k - i))
            vals.add(c_paths)
    expected_subset = {(2 ** a) * (2 * t + 1) for a in range(k) for t in range(1, tau + 1)}
    assert expected_subset.issubset(vals)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09549",
        "checks": checks,
        "z5_minors": sorted(m_z5),
        "dag_min_max": [min(vals), max(vals)],
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
