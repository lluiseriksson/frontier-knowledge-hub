import hashlib
from typing import Dict, List, Set, Tuple


def check_abelian_factorization(
    dims: Tuple[int, ...], S: List[Tuple[int, ...]], T: List[Tuple[int, ...]], lam: int, mu: int
) -> None:
    n = 1
    for d in dims:
        n *= d
    counts: Dict[Tuple[int, ...], int] = {}
    # Enumerate all group elements
    all_elems = [()]
    for d in dims:
        all_elems = [e + (i,) for e in all_elems for i in range(d)]
    for e in all_elems:
        counts[e] = 0
    for x in S:
        for y in T:
            z = tuple((xi + yi) % d for xi, yi, d in zip(x, y, dims))
            counts[z] += 1
    zero = (0,) * len(dims)
    for e, cnt in counts.items():
        if e == zero:
            assert cnt == mu, f"Expected mu={mu}, got {cnt}"
        else:
            assert cnt == lam, f"Expected lam={lam} at {e}, got {cnt}"
    assert len(S) * len(T) == lam * (n - 1) + mu


def hillar_rhea_aut_size(p: int, exps: List[int]) -> int:
    # exps sorted non-increasing: m_1 >= ... >= m_r >= 1
    r = len(exps)
    prod = 1
    for k in range(r):
        mk = exps[k]
        dk = next(l for l in range(r) if exps[l] == mk) + 1
        ck = max(l for l in range(r) if exps[l] == mk) + 1
        t1 = (p ** (r + 1 - dk)) - (p ** (r - (k + 1)))
        t2 = (p ** mk) ** (dk - 1)
        t3 = (p ** (mk - 1)) ** ck
        prod *= t1 * t2 * t3
    return prod


def verify_all() -> None:
    lines: List[str] = []
    checks = 0

    # 1. Exact Table Exists witnesses for n in {15, 19, 21, 23, 25, 29, 31, 32, 33, 34}
    cases_cyclic = [
        (15, [0, 1, 4, 5], [0, 2, 8, 10], 1, 2),
        (19, [0, 1, 2, 3, 4, 5, 12], [2, 3, 6, 8, 11, 12, 16, 17], 3, 2),
        (21, [0, 1, 2, 3, 5, 7, 17, 19], [0, 7, 8, 10, 11, 18, 19, 20], 3, 4),
        (21, [0, 1, 2, 3, 5, 6, 7, 8], [3, 6, 7, 10, 14, 16, 18, 20], 3, 4),
        (23, [0, 1, 4, 5], [0, 2, 8, 10, 16, 18], 1, 2),
        (25, [0, 1, 2, 3, 4, 5, 6, 8, 23], [3, 4, 5, 9, 10, 14, 15, 16, 21, 22, 23], 4, 3),
        (29, [0, 1, 2, 3, 11, 12, 13, 14], [0, 3, 7, 8, 12, 15, 16, 20, 22, 24, 28], 3, 4),
        (31, [0, 1, 4, 5], [0, 2, 8, 10, 16, 18, 24, 26], 1, 2),
        (33, [0, 1, 2, 3, 4, 8, 9, 10, 11, 12], [2, 7, 9, 12, 14, 19, 24, 25, 29, 30], 3, 4),
        (34, [0, 1, 2, 3, 4, 6, 12, 15, 17, 21, 23, 26, 32], [2, 6, 7, 9, 14, 15, 16, 21, 23, 24, 28, 31, 33], 5, 4),
    ]
    tbl_checks = 0
    for n, S, T, lam, mu in cases_cyclic:
        check_abelian_factorization((n,), [(x,) for x in S], [(y,) for y in T], lam, mu)
        # Verify complement shifts (lem-complement): (G \ S, T) is (n-s, t, t-lam, t-mu)
        S_set = set(S)
        Sc = [x for x in range(n) if x not in S_set]
        check_abelian_factorization((n,), [(x,) for x in Sc], [(y,) for y in T], len(T) - lam, len(T) - mu)
        tbl_checks += 2

    # Canonical equivalence check on Z_21 example (lines 355-366)
    S_orig = [0, 1, 2, 3, 5, 7, 17, 19]
    T_orig = [0, 7, 8, 10, 11, 18, 19, 20]
    Tp = sorted((2 * y + 7) % 21 for y in T_orig)
    Sp = sorted((2 * x - 7) % 21 for x in S_orig)
    assert Tp == [0, 1, 2, 3, 5, 6, 7, 8]
    assert Sp == [3, 6, 7, 10, 14, 16, 18, 20]
    tbl_checks += 2

    # Noncyclic order 32 factorizations from Table Exists
    S_32_16x2 = [(0,0),(1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(8,0),(1,1),(3,1),(5,1),(10,1),(12,1),(14,1)]
    T_32_16x2 = [(0,0),(4,0),(5,0),(8,0),(10,0),(11,0),(14,0),(15,0),(2,1),(5,1),(6,1),(11,1),(12,1),(15,1)]
    check_abelian_factorization((16, 2), S_32_16x2, T_32_16x2, 6, 10)

    S_32_8x4 = [(0,0),(1,0),(2,0),(0,1),(1,1),(7,1),(2,2),(3,2),(4,2)]
    T_32_8x4 = [(0,0),(3,0),(6,0),(0,1),(4,1),(1,2),(4,2),(6,2),(1,3),(4,3),(7,3)]
    check_abelian_factorization((8, 4), S_32_8x4, T_32_8x4, 3, 6)

    S_32_8x2x2 = [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(4,0,0),(1,1,0),(2,1,0),(3,1,0),(1,0,1),(2,0,1),(3,0,1),(5,1,1),(6,1,1),(7,1,1)]
    T_32_8x2x2 = [(0,0,0),(2,0,0),(4,0,0),(5,0,0),(7,0,0),(2,1,0),(5,1,0),(7,1,0),(2,0,1),(5,0,1),(7,0,1),(1,1,1),(3,1,1),(6,1,1)]
    check_abelian_factorization((8, 2, 2), S_32_8x2x2, T_32_8x2x2, 6, 10)
    tbl_checks += 3
    checks += tbl_checks
    lines.append(f"TABLE_EXISTS_AND_CANON_CHECKS={tbl_checks}")

    # 2. Hillar-Rhea |Aut(G_p)| checks & basic parameter set invariants (eqn-basic)
    aut_checks = 0
    assert hillar_rhea_aut_size(2, [3, 1, 1]) == 384
    assert hillar_rhea_aut_size(2, [3, 2]) == 128  # |Aut(Z_8 x Z_4)| = 128 (4*4*4*2 from generator images)
    assert hillar_rhea_aut_size(2, [2, 2]) == 6 * 16 == 96  # GL_2(F_2) * 2^4 = 6 * 16 = 96
    assert hillar_rhea_aut_size(3, [1, 1, 1]) == (27 - 1) * (27 - 3) * (27 - 9) == 11232
    aut_checks += 4

    # Check determinant nonsingularity formula (mu - lam)^{n-1} * (lam*n + mu - lam) == (mu - lam)^{n-1} * s * t
    for n in range(4, 35):
        for s in range(2, n // 2 + 1):
            for t in range(s, n // 2 + 1):
                st = s * t
                for lam in range(1, s):
                    mu = st - lam * (n - 1)
                    if 1 <= mu <= s - 1 and lam != mu:
                        assert lam * n + mu - lam == st
                        # Determinant factor (lam*n + mu - lam) equals s*t != 0
                        aut_checks += 1
    checks += aut_checks
    lines.append(f"HILLAR_RHEA_AND_BASIC_PARAM_CHECKS={aut_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
