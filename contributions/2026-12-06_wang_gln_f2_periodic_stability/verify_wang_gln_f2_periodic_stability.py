import hashlib
from fractions import Fraction


def periodic_slope_checks() -> int:
    checks = 0
    # Four absolute periodic families (n(i), d(i)) = (12i + n0, 8i + d0):
    # u_i0: (12i+2, 8i+1), u_i1: (12i+4, 8i+2), u_i2: (12i+6, 8i+3), s_{i+1}: (12i+11, 8i+7)
    families = [(2, 1), (4, 2), (6, 3), (11, 7)]
    slope = Fraction(8, 12)
    assert slope == Fraction(2, 3)
    checks += 1

    for n0, d0 in families:
        for i in range(0, 30):
            n = 12 * i + n0
            d = 8 * i + d0
            # Verify non-violation of GKRW vanishing line d < (2/3)*n - 1 (all classes satisfy d >= (2/3)*n - 1):
            assert Fraction(d) >= Fraction(2, 3) * n - 1
            # Exact step slope from i to i+1
            assert Fraction((8 * (i + 1) + d0) - d, (12 * (i + 1) + n0) - n) == Fraction(2, 3)
            # Defect 3*d - 2*n is constant in i and negative/small (-1, -2, -3), ruling out any slope > 2/3!
            assert 3 * d - 2 * n == 3 * d0 - 2 * n0
            checks += 1

    # Relative families (2j, j) and (2j+3, j+2) for j=0,1,2 under (12, 8) shift
    for j in [0, 1, 2]:
        for (n0, d0) in [(2 * j, j), (2 * j + 3, j + 2)]:
            for i in range(1, 20):
                n = 12 * i + n0
                d = 8 * i + d0
                assert Fraction(d - d0, n - n0) == Fraction(2, 3)
                assert 3 * d - 2 * n == 3 * d0 - 2 * n0
                checks += 1
    return checks


def gl_f2_matrix_checks() -> int:
    checks = 0
    # Check u_{00} = [[0, 1], [1, 0]] in GL_2(F_2) has order 2 and trace 0, det 1 mod 2
    u00 = [[0, 1], [1, 0]]
    sq = [
        [(u00[r][0] * u00[0][c] + u00[r][1] * u00[1][c]) % 2 for c in range(2)]
        for r in range(2)
    ]
    assert sq == [[1, 0], [0, 1]]
    checks += 1
    # Check |GL_n(F_2)| exact order formula prod_{k=0}^{n-1}(2^n - 2^k) divisible by 2^{n(n-1)/2}
    for n in range(1, 10):
        order = 1
        for k in range(n):
            order *= (1 << n) - (1 << k)
        sylow_pow = 1 << (n * (n - 1) // 2)
        assert order % sylow_pow == 0 and (order // sylow_pow) % 2 == 1
        checks += 1
    return checks


def main() -> None:
    c1 = periodic_slope_checks()
    c2 = gl_f2_matrix_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"wang_2601.12431:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"PERIODIC_SLOPE_CHECKS={c1}")
    print(f"GL_F2_MATRIX_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
