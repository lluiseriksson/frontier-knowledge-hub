import hashlib
import itertools
import json
import math
from fractions import Fraction


def multi_indices(k: int, n: int) -> list[tuple[int, ...]]:
    """All k-tuples of nonnegative integers summing to n."""
    if k == 1:
        return [(n,)]
    res = []
    for x0 in range(n + 1):
        for tail in multi_indices(k - 1, n - x0):
            res.append((x0,) + tail)
    return res


def exterior_k_complex_differential(k: int, n: int) -> list[list[Fraction]]:
    """
    Build exact total differential d^n: T(V)^n -> T(V)^{n+1} where
    V^{(x_1,...,x_k)} = k * Lambda^*(Z^k) (scalar weights 1 on basis subsets of {0..k-1}),
    and partial_i(e_S) = (-1)^{pos(i,S)} e_{S union {i}} if i not in S else 0.
    This guarantees partial_i^2 = 0 and partial_i partial_j + partial_j partial_i = 0.
    """
    dom_idx = multi_indices(k, n)
    cod_idx = multi_indices(k, n + 1)
    assert len(dom_idx) == math.comb(n + k - 1, k - 1)
    assert len(cod_idx) == math.comb(n + k, k - 1)

    cod_pos = {idx: j for j, idx in enumerate(cod_idx)}
    masks = list(range(1 << k))  # exterior algebra basis of dim 2^k
    dim_ext = 1 << k

    rows = len(cod_idx) * dim_ext
    cols = len(dom_idx) * dim_ext
    mat = [[Fraction(0)] * cols for _ in range(rows)]

    for ci, x in enumerate(dom_idx):
        for s_mask in masks:
            col = ci * dim_ext + s_mask
            for i in range(k):
                if (s_mask >> i) & 1:
                    continue
                # Koszul sign: number of elements in s_mask strictly less than i
                less_count = sum(1 for j in range(i) if (s_mask >> j) & 1)
                sign = Fraction(-1) if (less_count % 2) else Fraction(1)
                new_mask = s_mask | (1 << i)
                nxt_x = list(x)
                nxt_x[i] += 1
                ri = cod_pos[tuple(nxt_x)]
                row = ri * dim_ext + new_mask
                mat[row][col] += sign
    return mat


def matmul_zero(B: list[list[Fraction]], A: list[list[Fraction]]) -> bool:
    """Return True iff B * A == 0 identically."""
    rB, cB = len(B), len(B[0])
    rA, cA = len(A), len(A[0])
    assert cB == rA
    for i in range(rB):
        rowB = B[i]
        nz_k = [idx for idx, v in enumerate(rowB) if v != 0]
        if not nz_k:
            continue
        for j in range(cA):
            s = Fraction(0)
            for t in nz_k:
                s += rowB[t] * A[t][j]
            if s != 0:
                return False
    return True


def main() -> None:
    checks = 0

    # 1. Verify summand counts binom(n+k-1, k-1), subset filtration counts 2^k - 2, and d^{n+1} d^n = 0
    for k in range(2, 5):
        for n in range(0, 3 if k == 4 else 4):
            d_n = exterior_k_complex_differential(k, n)
            d_n1 = exterior_k_complex_differential(k, n + 1)
            assert matmul_zero(d_n1, d_n)
            checks += 1

    # 2. Verify 2^k - 2 canonically bounded subset filtrations & Lemma 4.2 E_0 slice counts
    for k in range(2, 8):
        subsets = []
        for size in range(1, k):
            for A in itertools.combinations(range(k), size):
                subsets.append(set(A))
        assert len(subsets) == (1 << k) - 2
        assert sum(math.comb(k, r) for r in range(1, k)) == (1 << k) - 2
        checks += 1

    # 3. Verify explicit slice decompositions & inclusion monotonicity F_A^s <= F_B^s for A subset B (k=3, 4)
    for k in (3, 4):
        n = 3
        pts = multi_indices(k, n)
        for A in (frozenset([0]), frozenset([0, 1])):
            for B in (frozenset([0, 1]), frozenset([0, 1, 2])):
                if not (A < B):
                    continue
                for s in range(0, n + 2):
                    fil_A = {x for x in pts if sum(x[i] for i in A) >= s}
                    fil_B = {x for x in pts if sum(x[i] for i in B) >= s}
                    assert fil_A.issubset(fil_B)
                    checks += 1
            # Partition of T(V)^n into slices sum_{i in A} x_i == p, for p = 0..n
            slice_union_count = 0
            for p in range(n + 1):
                q = n - p
                slice_p = [x for x in pts if sum(x[i] for i in A) == p]
                # Count equals binom(p + |A| - 1, |A| - 1) * binom(q + (k-|A|) - 1, (k-|A|) - 1)
                expected = math.comb(p + len(A) - 1, len(A) - 1) * math.comb(
                    q + (k - len(A)) - 1, (k - len(A)) - 1
                )
                assert len(slice_p) == expected
                slice_union_count += len(slice_p)
            assert slice_union_count == math.comb(n + k - 1, k - 1)
            checks += 1

    payload = {
        "arxiv_id": "2508.14348",
        "cycle": 1064,
        "checks_passed": checks,
        "formula": "2^k-2 filtrations; binom(n+k-1,k-1) summands; d^2=0",
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
