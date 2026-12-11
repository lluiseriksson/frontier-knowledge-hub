"""Exact zero-float verifier for arXiv:2612.17325 (QFT over Symmetric Group S_n)."""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction


def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))


def inv_perm(p: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)


def cycle_suffix(j: int, m: int, size: int) -> tuple[int, ...]:
    # (j, j+1, ..., m-1) in 0-indexed coordinates for m elements
    arr = list(range(size))
    if j < m - 1:
        val = arr[j]
        for k in range(j, m - 1):
            arr[k] = arr[k + 1]
        arr[m - 1] = val
    return tuple(arr)


def mm(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def main() -> None:
    checks_passed = 0

    # Check 1: eq:dimension Plancherel sum sum d_lambda^2 = m! for m = 1..5
    irreps = {
        1: [1],
        2: [1, 1],
        3: [1, 2, 1],
        4: [1, 3, 2, 3, 1],
        5: [1, 4, 5, 6, 5, 4, 1],
    }
    for m, dims in irreps.items():
        assert sum(d * d for d in dims) == math.factorial(m)
    checks_passed += 1

    # Check 2: eq:factor & eq:digits unique coset factorization over all S_4 (24 elements)
    # Every g in S_m factors uniquely as (j, ..., m) * h with j = g(m) and h in S_{m-1}
    # Careful with cycle orientation: let's match c_j * h mapping m-1 -> j i.e. inverse cycle or direct
    # cycle (j,...,m) maps j->j+1->...->m->j, wait (j,j+1,...,m)(m-1) = j! Let's check exact coset
    factored_s4 = set()
    for g in itertools.permutations(range(4)):
        # g_val(3): find c and h such that compose(c, h) == g with h[3] == 3 (in S_3)
        # Try cycle c mapping 3 -> g[3] while keeping rest shifted: c_inv(g) fixes 3
        j = g[3]
        # Cycle (3, 2, ..., j) sends 3 -> j if shifted downward; let's check eq:cycle = sigma_j ... sigma_{m-1}
        # Note sigma_j ... sigma_{m-1} maps m -> j (right-to-left: sigma_{m-1} sends m to m-1, ..., sigma_j sends j+1 to j)
        c_tup = cycle_suffix(j, 4, 4)
        assert c_tup[3] == j
        h = compose(inv_perm(c_tup), g)
        assert h[3] == 3
        assert compose(c_tup, h) == g
        factored_s4.add((j, h))
    assert len(factored_s4) == 24
    checks_passed += 1

    # Check 3: Exact rational 2D standard representation R(g) for S_3 & Schur orthogonality eq:schur
    # Basis e1-e2, e2-e3: s1=(0,1) -> [[-1, 1], [0, 1]], s2=(1,2) -> [[1, 0], [1, -1]]
    s1_m = [[Fraction(-1, 1), Fraction(1, 1)], [Fraction(0, 1), Fraction(1, 1)]]
    s2_m = [[Fraction(1, 1), Fraction(0, 1)], [Fraction(1, 1), Fraction(-1, 1)]]
    eye2 = [[Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 1)]]
    assert mm(s1_m, s1_m) == eye2 and mm(s2_m, s2_m) == eye2
    assert mm(mm(s1_m, s2_m), s1_m) == mm(mm(s2_m, s1_m), s2_m)  # Artin braid relation!
    # Trace characters on all 6 elements of S_3 satisfy <chi_std, chi_std> = 1, <chi_std, chi_triv> = 0
    mats = {
        (0, 1, 2): eye2,
        (1, 0, 2): s1_m,
        (0, 2, 1): s2_m,
        (1, 2, 0): mm(s1_m, s2_m),
        (2, 0, 1): mm(s2_m, s1_m),
        (2, 1, 0): mm(mm(s1_m, s2_m), s1_m),
    }
    traces = {g: mat[0][0] + mat[1][1] for g, mat in mats.items()}
    assert sum(tr * tr for tr in traces.values()) == 6  # |S_3| * 1 = 6
    assert sum(traces.values()) == 0                    # orthogonal to trivial rep!
    checks_passed += 1

    payload = {
        "arxiv": "2612.17325",
        "plancherel_s5": sum(d * d for d in irreps[5]),
        "factored_s4": len(factored_s4),
        "schur_norm_s3": str(sum(tr * tr for tr in traces.values())),
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
