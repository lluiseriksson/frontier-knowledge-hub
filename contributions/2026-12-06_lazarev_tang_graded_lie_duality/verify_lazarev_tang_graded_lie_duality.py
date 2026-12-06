import hashlib


def dualizing_degree(evens: list[int], odds: list[int]) -> int:
    # Paper line 403: |V| := n - sum |e_i| + sum |eps_j|
    return len(evens) - sum(evens) + sum(odds)


def dg_contractible_degree_checks() -> int:
    checks = 0
    # Check V_1 (even coboundary: eps in odd deg 2k-1, e = d(eps) in even deg 2k) => contribution 1 - 2k + (2k-1) = 0!
    # Check V_2 (odd coboundary: e in even deg 2k, eps = d(e) in odd deg 2k+1) => contribution 1 - 2k + (2k+1) = 2!
    base_e = [0, 2, -2, 4]
    base_o = [1, 3, -1]
    base_val = dualizing_degree(base_e, base_o)
    for k in range(-5, 6):
        # Add contractible pair of type V_1: odd generator (2k-1) -> even coboundary 2k
        v1_e = base_e + [2 * k]
        v1_o = base_o + [2 * k - 1]
        assert dualizing_degree(v1_e, v1_o) == base_val

        # Add contractible pair of type V_2: even generator 2k -> odd coboundary (2k+1)
        v2_e = base_e + [2 * k]
        v2_o = base_o + [2 * k + 1]
        assert dualizing_degree(v2_e, v2_o) == base_val + 2
        assert (dualizing_degree(v2_e, v2_o) - base_val) % 2 == 0
        checks += 1
    return checks


def supertrace_bracket_checks() -> int:
    checks = 0
    # Supermatrix algebra gl(m|n) over Z: X = [[A, B],[C, D]], parity-0 (A,D), parity-1 (B,C)
    # Supercommutator [X, Y]_s = XY - (-1)^{|X||Y|} YX ALWAYS satisfies str([X, Y]_s) = tr_0 - tr_1 = 0!
    for m, n in [(1, 1), (2, 1), (2, 2), (3, 2)]:
        sz = m + n

        def str_mat(mat):
            return sum(mat[i][i] for i in range(m)) - sum(mat[m + j][m + j] for j in range(n))

        def mmul(x, y):
            return [[sum(x[i][k] * y[k][j] for k in range(sz)) for j in range(sz)] for i in range(sz)]

        # Build test even matrices E0, odd matrices O1, O2
        e0 = [[(i + j + 1) % 3 if ((i < m) == (j < m)) else 0 for j in range(sz)] for i in range(sz)]
        o1 = [[(i - j + 2) if ((i < m) != (j < m)) else 0 for j in range(sz)] for i in range(sz)]
        o2 = [[(2 * i + j) if ((i < m) != (j < m)) else 0 for j in range(sz)] for i in range(sz)]
        # Wait: for super-Lie bracket: [even, even] = XY - YX; [even, odd] = XY - YX; [odd, odd] = XY + YX!
        prod_ee = mmul(e0, e0)
        br_eo = [[mmul(e0, o1)[i][j] - mmul(o1, e0)[i][j] for j in range(sz)] for i in range(sz)]
        br_oo = [[mmul(o1, o2)[i][j] + mmul(o2, o1)[i][j] for j in range(sz)] for i in range(sz)]
        assert str_mat(br_eo) == 0
        assert str_mat(br_oo) == 0
        # Also test non-trivial distinct even pair E0, E0_b
        e0b = [[(2 * i - j + 1) % 5 if ((i < m) == (j < m)) else 0 for j in range(sz)] for i in range(sz)]
        br_ee = [[mmul(e0, e0b)[i][j] - mmul(e0b, e0)[i][j] for j in range(sz)] for i in range(sz)]
        assert str_mat(br_ee) == 0
        checks += 3
    return checks


def main() -> None:
    c1 = dg_contractible_degree_checks()
    c2 = supertrace_bracket_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"lazarev_tang_2601.16375:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"DG_CONTRACTIBLE_DEGREE_CHECKS={c1}")
    print(f"SUPERTRACE_BRACKET_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
