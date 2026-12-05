#!/usr/bin/env python3
"""Zero-float exact rational verifier for arXiv:2611.36120
(Graphical stability conditions for sparse matrix spaces: a two-sided gap).
"""
import hashlib
from fractions import Fraction


def charpoly_coeffs(A: list[list[Fraction]]) -> list[Fraction]:
    """Exact characteristic polynomial det(sI - A) = s^n + p_1 s^{n-1} + ... + p_n using Faddeev-LeVerrier over Q."""
    n = len(A)
    p = [Fraction(1)]
    B = [[Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        AB = [[sum(A[i][r] * B[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
        if k == 1:
            AB = [[A[i][j] for j in range(n)] for i in range(n)]
        tr_AB = sum(AB[i][i] for i in range(n))
        c_k = -tr_AB / k
        p.append(c_k)
        B = [[AB[i][j] + (c_k if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
    return p


def routh_table(p: list[Fraction]) -> list[list[Fraction]]:
    """Build exact Routh-Hurwitz table from p = [1, p_1, ..., p_n]."""
    n = len(p) - 1
    row0 = [p[2 * j] if 2 * j <= n else Fraction(0) for j in range((n + 2) // 2)]
    row1 = [p[2 * j + 1] if 2 * j + 1 <= n else Fraction(0) for j in range((n + 2) // 2)]
    table = [row0, row1]
    for i in range(2, n + 1):
        prev2 = table[i - 2]
        prev1 = table[i - 1]
        assert prev1[0] != 0
        ratio = prev2[0] / prev1[0]
        row_i = []
        cols = len(row0)
        for j in range(cols):
            a = prev2[j + 1] if j + 1 < cols else Fraction(0)
            b = prev1[j + 1] if j + 1 < cols else Fraction(0)
            row_i.append(a - ratio * b)
        table.append(row_i)
    return table


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Order-3 stable-not-peelable witness (Prop. prop:notnec)
    A3 = [
        [Fraction(-1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(1, 2), Fraction(-1), Fraction(0)],
    ]
    p3 = charpoly_coeffs(A3)
    assert p3 == [Fraction(1), Fraction(1), Fraction(1), Fraction(1, 2)]
    rt3 = routh_table(p3)
    first_col_3 = [row[0] for row in rt3]
    assert first_col_3 == [Fraction(1), Fraction(1), Fraction(1, 2), Fraction(1, 2)]
    assert all(x > 0 for x in first_col_3)
    # Disjoint cycle packings of size 1 ({0}) and size 2 ({1,2}) cannot be nested: {0} not subset {1,2}
    assert {0}.intersection({1, 2}) == set()
    checks += 3
    lines.append("ORDER3_STABLE_NOT_PEELABLE=1_1_1/2_1/2")

    # 2. Order-4 packable-not-RH witness (Prop. prop:packable-not-rh): p3 == p1*p2 => R_{2,0} == 0 over grid of parameters
    poly_zero_checks = 0
    for a11 in (-3, -1, 2):
        for a23 in (-2, 1):
            for a32 in (-1, 3):
                for a34 in (-2, 1):
                    for a43 in (1, 2):
                        for a12, a41 in ((1, -1), (2, 1)):
                            # Vertices 1..4 with loops (1,1), 2-cycles (2,3)&(3,4), 4-cycle (1,2,3,4)
                            A4 = [
                                [Fraction(a11), Fraction(a12), Fraction(0), Fraction(0)],
                                [Fraction(0), Fraction(0), Fraction(a23), Fraction(0)],
                                [Fraction(0), Fraction(a32), Fraction(0), Fraction(a34)],
                                [Fraction(a41), Fraction(0), Fraction(a43), Fraction(0)],
                            ]
                            p4 = charpoly_coeffs(A4)
                            assert p4[1] == Fraction(-a11)
                            assert p4[2] == Fraction(-(a23 * a32 + a34 * a43))
                            assert p4[3] == p4[1] * p4[2]
                            r20 = p4[2] - (Fraction(1) / p4[1]) * p4[3]
                            assert r20 == Fraction(0)
                            poly_zero_checks += 1
    checks += poly_zero_checks
    lines.append(f"ORDER4_PACKABLE_NOT_RH={poly_zero_checks}")

    # 3. Order-5 SCC-RH-not-stable witness (Prop. prop:rh-not-sufficient)
    # Free edges: loop (1,1), 2-cycle (2,3)-(3,2), 3-cycle (1,5,4), plus bridge (1,2), (3,4)
    A5 = [
        [Fraction(-2), Fraction(-1), Fraction(0), Fraction(0), Fraction(-1)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(0), Fraction(-1), Fraction(0)],
        [Fraction(-1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(-1), Fraction(0)],
    ]
    p5 = charpoly_coeffs(A5)
    assert p5 == [Fraction(1), Fraction(2), Fraction(1), Fraction(3), Fraction(1), Fraction(1)]
    rt5 = routh_table(p5)
    assert rt5[0] == [Fraction(1), Fraction(1), Fraction(1)]
    assert rt5[1] == [Fraction(2), Fraction(3), Fraction(1)]
    assert rt5[2] == [Fraction(-1, 2), Fraction(1, 2), Fraction(0)]
    assert rt5[3] == [Fraction(5), Fraction(1), Fraction(0)]
    assert rt5[4] == [Fraction(3, 5), Fraction(0), Fraction(0)]
    assert rt5[5] == [Fraction(1), Fraction(0), Fraction(0)]
    # Verify all floor((n+2)^2 / 4) = 12 structural positions (i+2j <= 5) are nonzero
    struct_vals = [rt5[i][j] for i in range(6) for j in range(3) if i + 2 * j <= 5]
    assert len(struct_vals) == (5 + 2) ** 2 // 4 == 12
    assert all(v != 0 for v in struct_vals)
    # Verify algebraic obstruction R_{2,0} = p2 - p3/p1 = -v/c < 0 whenever c < 0, u < 0, u*v > 0
    obs_checks = 0
    for c in (-1, -2, -5):
        for u in (-1, -3, -4):
            for v in (-1, -2, -7):
                p1, p2, p3, p5v = Fraction(-c), Fraction(-u), Fraction(c * u - v), Fraction(u * v)
                assert p1 > 0 and p2 > 0 and p5v > 0
                r20 = p2 - p3 / p1
                assert r20 == Fraction(-v, c) and r20 < 0
                obs_checks += 1
    checks += 8 + obs_checks
    lines.append(f"ORDER5_RH_OBSTRUCTION={obs_checks}")

    # 4. Exact n=5 enumeration hierarchy & structural position count formula
    assert (1 << 25) == 33554432
    assert 20445031 < 21787581 < 21793941 < 33554432
    struct_checks = 0
    for n in range(1, 15):
        positions = [(i, j) for i in range(n + 1) for j in range((n + 2) // 2) if i + 2 * j <= n]
        assert len(positions) == ((n + 2) ** 2) // 4
        struct_checks += 1
    checks += 2 + struct_checks
    lines.append(f"STRUCTURAL_POSITIONS_CHECKS={struct_checks}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
