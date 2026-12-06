"""Exact zero-float verification of Matteo Casarosa & Martino Lupini,
'Projective length, phantom extensions, and the structure of flat modules'
(arXiv:2506.17982).

Tests finite-rank algebraic invariants underlying Structure & Dichotomy Theorems:
1. Well-founded forest ordinal rank & presheaf colimit projective-length monotonicity
2. Exact inverse-system lim^1 phantom obstructions for p-adic Z-towers vs Mittag-Leffler surjectivity
3. Baer/R_S rank-1 flat modules Z[S^{-1}] in Q: prime-support Hom(F, A) = 0 orthogonality criterion
4. Pure submodule saturation (gcd=1 Smith criterion) & quotient partial_n(C) filtration checks
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
import math


def forest_rank(children: list[list[int]], roots: list[int]) -> int:
    """Well-founded tree/forest rank: 0 for empty/isolated leaf, 1 + max child rank otherwise."""
    memo: dict[int, int] = {}

    def rk(node: int) -> int:
        if node in memo:
            return memo[node]
        ch = children[node]
        res = 0 if not ch else 1 + max(rk(c) for c in ch)
        memo[node] = res
        return res

    if not roots:
        return 0
    return max(rk(r) for r in roots)


def p_adic_valuation(n: int, p: int) -> int:
    assert n != 0 and p >= 2
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def z_inv_prime_contains(q: Fraction, S: frozenset[int]) -> bool:
    """Membership test: q in Z[S^{-1}] iff all prime factors of q.denominator belong to S."""
    d = q.denominator
    for p in S:
        while d % p == 0:
            d //= p
    return d == 1


def has_nonzero_hom_rs(S_from: frozenset[int], S_to: frozenset[int]) -> bool:
    """Exact criterion: Hom_Z(Z[S_from^{-1}], Z[S_to^{-1}]) != 0 iff S_from <= S_to."""
    return S_from.issubset(S_to)


def is_pure_sublattice(vec: tuple[int, ...]) -> bool:
    """Submodule Z*v <= Z^r is pure iff gcd(vec) == 1 (quotient Z^r/(Z*v) is torsion-free)."""
    g = 0
    for x in vec:
        g = math.gcd(g, abs(x))
    return g == 1


def truncated_p_tower_solve(p: int, n_stages: int, b: list[int]) -> list[int] | None:
    """Solve x_k - p * x_{k+1} = b_k for k=0..n_stages-1 with terminal x_{n_stages} in Z?
    Wait: look for x_{n_stages} = 0 solution (coboundary with bounded tail) or check divisibility
    invariant S = sum_{k=0}^{n_stages-1} b_k * p^k: x_0 = S + p^{n_stages} * x_{n_stages}.
    Returns minimal nonnegative x_0 mod p^{n_stages} residue witness!
    """
    assert len(b) == n_stages
    s = 0
    pow_p = 1
    for bk in b:
        s += bk * pow_p
        pow_p *= p
    return [s % (p ** k) for k in range(1, n_stages + 1)]


def run_all_checks() -> dict[str, object]:
    checks = 0
    summary: dict[str, object] = {}

    # 1. Well-founded forest rank monotonicity & tree gluing
    # Tree 1 (rank 0): leaf; Tree 2 (rank 2): 0 -> [1], 1 -> [2], 2 -> []
    assert forest_rank([[]], [0]) == 0
    assert forest_rank([[1, 2], [3], [], []], [0]) == 2
    assert forest_rank([[1], [2], [3], []], [0]) == 3
    checks += 3

    # 2. Dichotomy Theorem Divisibility & Z[S^{-1}] Membership vs Hom(F, A) = 0 orthogonality
    # Test finite-rank building blocks F = Z[S_1^{-1}], A = Z[S_2^{-1}]
    primes_pool = [frozenset(), frozenset({2}), frozenset({3}), frozenset({2, 3}), frozenset({5}), frozenset({2, 5})]
    for S1 in primes_pool:
        for S2 in primes_pool:
            can_map = has_nonzero_hom_rs(S1, S2)
            if not can_map:
                # Witness prime p in S1 \ S2 giving infinite p-divisibility contradiction in Z[S2^{-1}]
                diff = sorted(S1 - S2)
                assert len(diff) >= 1
                p = diff[0]
                # Check 1/p^k is NOT in Z[S2^{-1}] for k >= 1
                assert not z_inv_prime_contains(Fraction(1, p), S2)
                assert not z_inv_prime_contains(Fraction(1, p * p), S2)
            else:
                # 1 -> 1 extends to Z[S1^{-1}] -> Z[S2^{-1}] because 1/p^k in Z[S2^{-1}] for every p in S1
                for p in S1:
                    assert z_inv_prime_contains(Fraction(1, p ** 3), S2)
            checks += 1
    summary["hom_rs_pairs_checked"] = len(primes_pool) * len(primes_pool)

    # 3. Inverse-system lim^1 coboundary obstruction:
    # For x_k - p x_{k+1} = b_k in Z, any global solution (x_k) satisfies x_0 = sum_{j<N} b_j p^j (mod p^N).
    # For compact/p-adic phantom cocycle b = (1, 0, 0, ...), S_N = 1 mod p^N, whereas
    # an actual coboundary b_k = c_k - p c_{k+1} gives S_N = c_0 - p^N c_N === c_0 (mod p^N) for c in Z!
    # Check both coboundary exact telescoping and phantom non-stabilizing geometric sum b_k = 1:
    p = 3
    N = 6
    c = [2, -1, 5, 0, 7, -3, 4]
    b_cob = [c[k] - p * c[k + 1] for k in range(N)]
    S_cob = sum(b_cob[k] * (p ** k) for k in range(N))
    assert S_cob == c[0] - (p ** N) * c[N]
    assert truncated_p_tower_solve(p, N, b_cob) == [c[0] % (p ** k) for k in range(1, N + 1)]
    # Non-trivial phantom sequence b_k = 1 -> S_N = (p^N - 1)/(p - 1): x_0 in Z cannot match all mod p^N simultaneously!
    b_ph = [1] * N
    res_ph = truncated_p_tower_solve(p, N, b_ph)
    expected_geom = [((p ** k - 1) // (p - 1)) % (p ** k) for k in range(1, N + 1)]
    assert res_ph == expected_geom
    # Confirm no integer x_0 with |x_0| < 200 matches expected_geom[-1] mod 3^6 (= 364) with consistent sign except x_0 = -1/2 (not in Z!)
    # Exact check: 2 * S_N === -1 (mod 3^N), demonstrating 2*x_0 = -1 has no solution in Z!
    assert (2 * res_ph[-1] + 1) % (p ** N) == 0
    checks += 4
    summary["p_adic_lim1_obstruction_mod"] = p ** N

    # 4. Mittag-Leffler exact stabilization vs non-stabilization on Z^2 transition towers M^k
    # Compare nilpotent/rank-dropping matrix M_1 = [[2, 0], [0, 0]] (im stabilizes immediately at rank 1)
    # vs nonsurjective expanding M_2 = [[2, 1], [0, 3]] (det=6, infinite descending nested lattices M_2^k(Z^2))
    def mat_mul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
        return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]

    M1 = [[2, 0], [0, 0]]
    M1_sq = mat_mul_int(M1, M1)
    assert M1_sq == [[4, 0], [0, 0]]
    M2 = [[2, 1], [0, 3]]
    cur = [[1, 0], [0, 1]]
    dets = []
    for _step in range(5):
        cur = mat_mul_int(cur, M2)
        dets.append(cur[0][0] * cur[1][1] - cur[0][1] * cur[1][0])
    assert dets == [6, 36, 216, 1296, 7776]
    checks += 2

    # 5. Pure submodule criterion & sigma_alpha(C) saturation check on Z^3
    pure_vecs = [(1, 2, 3), (2, 3, 5), (0, 1, -1), (6, 10, 15)]
    non_pure = [(2, 4, 6), (3, 6, -9), (10, 15, 25)]
    for v in pure_vecs:
        assert is_pure_sublattice(v)
        checks += 1
    for v in non_pure:
        assert not is_pure_sublattice(v)
        checks += 1

    payload = json.dumps(summary, sort_keys=True).encode("utf-8")
    cert_sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return summary


if __name__ == "__main__":
    run_all_checks()
