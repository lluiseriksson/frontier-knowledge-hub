"""Exact integer and exhaustive tree-shattering verification for arXiv:2611.26721."""

from fractions import Fraction
import hashlib
import itertools
import json


def exact_ldim(n_pts: int, rows: tuple[int, ...]) -> int:
    """Exact Littlestone dimension by recursive game-tree DP on bitmask hypothesis sets.

    Each hypothesis h is an int bitmask over n_pts domain points (0..n_pts-1).
    """
    memo: dict[tuple[int, int], int] = {}

    def solve(mask_pts: int, hyps: tuple[int, ...]) -> int:
        if not hyps:
            return -1
        if len(hyps) == 1 or mask_pts == 0:
            return 0
        key = (mask_pts, hyps)
        if key in memo:
            return memo[key]
        best = 0
        for x in range(n_pts):
            if not ((mask_pts >> x) & 1):
                continue
            h0 = tuple(h for h in hyps if ((h >> x) & 1) == 0)
            h1 = tuple(h for h in hyps if ((h >> x) & 1) == 1)
            if h0 and h1:
                rem_pts = mask_pts ^ (1 << x)
                val = 1 + min(solve(rem_pts, h0), solve(rem_pts, h1))
                if val > best:
                    best = val
        memo[key] = best
        return best

    return solve((1 << n_pts) - 1, tuple(sorted(set(rows))))


def dual_matrix(n_pts: int, rows: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
    """Transpose binary concept matrix: H^* subseteq {0,1}^H."""
    hyps = tuple(sorted(set(rows)))
    m = len(hyps)
    dual_rows = []
    for x in range(n_pts):
        mask = 0
        for i, h in enumerate(hyps):
            if (h >> x) & 1:
                mask |= 1 << i
        dual_rows.append(mask)
    return m, tuple(sorted(set(dual_rows)))


def exact_tdim(n_pts: int, rows: tuple[int, ...]) -> int:
    """Exact threshold dimension: max k with h_i(x_j) = 1 iff i <= j."""
    hyps = list(sorted(set(rows)))
    for k in range(min(n_pts, len(hyps)), 0, -1):
        # Backtracking search for sequences of length k
        def search(used_h: list[int], used_x: list[int]) -> bool:
            i = len(used_h)
            if i == k:
                return True
            for h in hyps:
                if h in used_h:
                    continue
                # For already chosen x_j (j < i), require h(x_j) == 0 since i > j
                if any((h >> xj) & 1 for xj in used_x):
                    continue
                for x in range(n_pts):
                    if x in used_x:
                        continue
                    # For earlier h_a (a < i), require h_a(x) == 1 and require h(x) == 1
                    if ((h >> x) & 1) == 1 and all(((ha >> x) & 1) == 1 for ha in used_h):
                        if search(used_h + [h], used_x + [x]):
                            return True
            return False

        if search([], []):
            return k
    return 0


def check_N_sequence_and_bounds() -> int:
    checks = 0
    Nj = 2  # N_0 = 2 = (3^1 + 1)/2
    for j in range(15):
        assert 2 * Nj == (3 ** (j + 1)) + 1
        Nnext = 3 * Nj - 1
        assert Nnext == Nj + (2 * Nj - 1)
        assert 2 * Nnext == (3 ** (j + 2)) + 1
        Nj = Nnext
        checks += 1

    # Theorem 1 bound check for d = 0..10: Ldim <= (3^{2d+1} - 1)/2 < (3/2) * 9^d
    N_even = 2
    for d in range(10):
        bound = N_even - 1
        assert 2 * bound == (3 ** (2 * d + 1)) - 1
        assert Fraction(bound, 1) < Fraction(3, 2) * (9 ** d)
        # Tightness lower witness on {0,1}^{2^d} has Ldim = 2^d >= d
        assert (2 ** d) <= bound
        N_odd = 3 * N_even - 1
        N_even = 3 * N_odd - 1
        checks += 1
    return checks


def check_exact_finite_classes() -> int:
    checks = 0
    # 1. Full cubes {0,1}^{2^d} for d = 1 (n=2) and d = 2 (n=4), plus d = 0 (n=1)
    for d, n_pts in ((0, 1), (1, 2), (2, 4)):
        rows = tuple(range(1 << n_pts))
        ld = exact_ldim(n_pts, rows)
        m_dual, d_rows = dual_matrix(n_pts, rows)
        lds = exact_ldim(m_dual, d_rows)
        td = exact_tdim(n_pts, rows)
        td_dual = exact_tdim(m_dual, d_rows)
        assert ld == 2 ** d == n_pts
        assert lds == d
        assert td == td_dual
        assert td <= (1 << (ld + 1)) - 1 and td <= (1 << (lds + 1)) - 1
        assert Fraction(ld, 1) <= Fraction(3 ** (2 * lds + 1) - 1, 2)
        checks += 1

    # 2. Threshold ladders & non-trivial 4-point classes: verify Thm 1, Fact 3 (subadditivity), Fact 4 (tdim)
    test_classes = [
        (4, (0b0000, 0b1000, 0b1100, 0b1110, 0b1111)),  # length-4 threshold + all-0
        (4, (0b0001, 0b0010, 0b0100, 0b1000, 0b0011, 0b1100)),
        (4, (0b0000, 0b0001, 0b0011, 0b0101, 0b1010, 0b1111)),
        (5, (0b11111, 0b01111, 0b00111, 0b00011, 0b00001)),  # pure 5-threshold
        (4, tuple(range(0, 16, 2)) + (0b0001, 0b0101, 0b1111)),
    ]
    for n_pts, rows in test_classes:
        ld = exact_ldim(n_pts, rows)
        m_dual, d_rows = dual_matrix(n_pts, rows)
        lds = exact_ldim(m_dual, d_rows)
        td = exact_tdim(n_pts, rows)
        td_dual = exact_tdim(m_dual, d_rows)
        assert td == td_dual
        assert ld <= (3 ** (2 * lds + 1) - 1) // 2
        assert lds <= (3 ** (2 * ld + 1) - 1) // 2
        if td >= 1:
            assert (1 << ld) >= td or (ld >= td.bit_length() - 1)
            assert lds >= td.bit_length() - 1  # Fact 4 on dual: floor(log2(td)) <= Ldim^*
        # Fact 3 subadditivity over every proper subset X' subseteq [n_pts]
        full_mask = (1 << n_pts) - 1
        for x_sub in range(1, full_mask):
            c_sub = tuple(h & x_sub for h in rows)
            c_rem = tuple(h & (full_mask ^ x_sub) for h in rows)
            assert ld <= exact_ldim(n_pts, c_sub) + exact_ldim(n_pts, c_rem)
            checks += 1
        checks += 1
    return checks


def main() -> None:
    c_seq = check_N_sequence_and_bounds()
    c_fin = check_exact_finite_classes()
    total = c_seq + c_fin
    payload = json.dumps({"seq": c_seq, "finite_classes": c_fin, "total": total}, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"SEQ_CHECKS={c_seq}")
    print(f"FINITE_CLASS_CHECKS={c_fin}")
    print(f"TOTAL_CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
