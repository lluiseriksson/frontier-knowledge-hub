"""Exact zero-float verifier for arXiv:2612.06725 (Non-Commutative Circuit Lower Bounds)."""
import hashlib
import json
from fractions import Fraction


def num_intervals(n: int) -> int:
    """Empty interval plus all [i, j] with 1 <= i <= j <= n."""
    return n * (n + 1) // 2 + 1


def product_gate_expansion_cost(n: int) -> tuple[int, int]:
    """Exact count of multiplication and sum gates introduced per product gate of Phi."""
    mult_gates = 1  # (u, empty) * (w, empty)
    sum_gates = 0
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            length = j - i + 1
            mult_gates += length + 1  # k in [i-1 .. j]
            sum_gates += 1
    return mult_gates, sum_gates


def greedy_balanced_child(total_len: int, left_len: int, right_len: int, n: int) -> int:
    """Verify balanced cut step: total >= 2n/3 -> larger child >= n/3."""
    assert left_len + right_len == total_len
    assert Fraction(total_len) >= Fraction(2 * n, 3)
    chosen = max(left_len, right_len)
    assert Fraction(chosen) >= Fraction(n, 3)
    return chosen


def main() -> None:
    checks: dict[str, object] = {}

    # 1. Interval count & exact product-gate expansion algebra (lemma:ordering-gates)
    expansion_summary = {}
    for n in range(1, 16):
        iv = num_intervals(n)
        assert iv == (n * (n + 1)) // 2 + 1
        m_cnt, s_cnt = product_gate_expansion_cost(n)
        # sum_{1 <= i <= j <= n} (j - i + 2) + 1 = n(n+1)(n+5)/6 + 1
        expected_m = n * (n + 1) * (n + 5) // 6 + 1
        assert m_cnt == expected_m
        assert s_cnt == iv - 1
        assert m_cnt + s_cnt <= (n + 2) * iv
        if n in (3, 6, 10, 15):
            expansion_summary[str(n)] = {"intervals": iv, "mult_gates": m_cnt, "sum_gates": s_cnt}
    checks["ordering_gates"] = expansion_summary

    # 2. Structural theorem balanced cut invariant: n >= 3 guarantees n/3 <= |I_v| < 2n/3
    balanced_examples = {}
    for n in range(3, 30):
        found = [L for L in range(1, n + 1) if Fraction(n, 3) <= Fraction(L) < Fraction(2 * n, 3)]
        assert len(found) >= 1
        # Check every split of a gate with length >= 2n/3 gives a child >= n/3
        for total in range((2 * n + 2) // 3, n + 1):
            for left in range(0, total + 1):
                c = greedy_balanced_child(total, left, total - left, n)
                assert 3 * c >= n
        if n in (3, 4, 9, 25):
            balanced_examples[str(n)] = found
    checks["balanced_window"] = balanced_examples

    # 3. Finite n=3 non-commutative tensor product f_i \otimes g_i check on ordered words
    # Ordered monomials in X_1 x X_2 x X_3 have 2^3 = 8 basis words
    words_left = [(0,), (1,)]  # J = {1}, |J|=1 >= 3/3 = 1 and < 2
    words_right = [(0, 0), (0, 1), (1, 0), (1, 1)]  # complement {2,3}
    f_vec = {w: Fraction(i + 2) for i, w in enumerate(words_left)}
    g_vec = {w: Fraction(3 * j + 1) for j, w in enumerate(words_right)}
    tensor_prod = {wl + wr: f_vec[wl] * g_vec[wr] for wl in words_left for wr in words_right}
    assert len(tensor_prod) == 8
    assert sum(tensor_prod.values()) == sum(f_vec.values()) * sum(g_vec.values())
    checks["tensor_norm_sum"] = str(sum(tensor_prod.values()))

    digest = hashlib.sha256(json.dumps(checks, sort_keys=True).encode()).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")


if __name__ == "__main__":
    main()
