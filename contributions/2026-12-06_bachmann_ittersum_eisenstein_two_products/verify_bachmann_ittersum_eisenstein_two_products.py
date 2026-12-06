import hashlib
import json
import math
from fractions import Fraction

Poly = dict[tuple[int, int], Fraction]


def poly_add(p: Poly, q: Poly, sign: int = 1) -> Poly:
    res: Poly = dict(p)
    for m, v in q.items():
        nv = res.get(m, Fraction(0)) + sign * v
        if nv == 0:
            res.pop(m, None)
        else:
            res[m] = nv
    return res


def poly_mul(p: Poly, q: Poly) -> Poly:
    res: Poly = {}
    for (a1, b1), v1 in p.items():
        for (a2, b2), v2 in q.items():
            m = (a1 + a2, b1 + b2)
            nv = res.get(m, Fraction(0)) + v1 * v2
            if nv == 0:
                res.pop(m, None)
            else:
                res[m] = nv
    return res


def poly_scale(p: Poly, c: Fraction) -> Poly:
    if c == 0:
        return {}
    return {m: v * c for m, v in p.items()}


def solve_rational_linear_span(basis_polys: list[Poly], target: Poly) -> list[Fraction]:
    """Exact Gaussian elimination over Q to express target as linear combination of basis_polys."""
    monoms = sorted(set(target.keys()).union(*(p.keys() for p in basis_polys)))
    m = len(monoms)
    k = len(basis_polys)
    # Augmented matrix m x (k + 1)
    mat = []
    for row_m in monoms:
        row = [bp.get(row_m, Fraction(0)) for bp in basis_polys] + [target.get(row_m, Fraction(0))]
        mat.append(row)

    pivots: list[int] = []
    r = 0
    for c in range(k):
        if r >= m:
            break
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = Fraction(1, 1) / mat[r][c]
        mat[r] = [x * inv for x in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [mat[i][j] - f * mat[r][j] for j in range(k + 1)]
        pivots.append(c)
        r += 1

    for i in range(r, m):
        assert mat[i][k] == 0
    coeffs = [Fraction(0)] * k
    for idx, pc in enumerate(pivots):
        coeffs[pc] = mat[idx][k]
    return coeffs


def main() -> None:
    checks = 0
    max_n = 14

    # 1. Exact c_n(A, B) polynomials for n = 2..max_n via quadratic recurrence
    c: dict[int, Poly] = {
        2: {(1, 0): Fraction(1, 5)},
        3: {(0, 1): Fraction(1, 7)},
    }
    for n in range(4, max_n + 1):
        s: Poly = {}
        for a in range(2, n - 1):
            b = n - a
            s = poly_add(s, poly_mul(c[a], c[b]))
        c[n] = poly_scale(s, Fraction(3, (n - 3) * (2 * n + 1)))

    # Cross-check exact Table 1 values up to n=11
    assert c[4] == {(2, 0): Fraction(1, 75)}
    assert c[5] == {(1, 1): Fraction(3, 385)}
    assert c[6] == {(3, 0): Fraction(2, 4875), (0, 2): Fraction(1, 637)}
    assert c[7] == {(2, 1): Fraction(2, 5775)}
    assert c[8] == {(4, 0): Fraction(1, 82875), (1, 2): Fraction(12, 119119)}
    assert c[9] == {(3, 1): Fraction(29, 2377375), (0, 3): Fraction(1, 84721)}
    assert c[10] == {(5, 0): Fraction(2, 6215625), (2, 2): Fraction(97, 19654635)}
    assert c[11] == {(4, 1): Fraction(778, 1991900625), (1, 3): Fraction(246, 260275015)}
    checks += 8

    # 2. Newton power sums p_n(A, B) of u^3 - A u - B: p_0=3, p_1=0, p_2=2A, p_n = A p_{n-2} + B p_{n-3}
    p: dict[int, Poly] = {
        0: {(0, 0): Fraction(3)},
        1: {},
        2: {(1, 0): Fraction(2)},
    }
    A_poly: Poly = {(1, 0): Fraction(1)}
    B_poly: Poly = {(0, 1): Fraction(1)}
    for n in range(3, max_n + 1):
        p[n] = poly_add(poly_mul(A_poly, p[n - 2]), poly_mul(B_poly, p[n - 3]))

    # 3. Verify c_tilde_n in Z_(2)[A, B] and c_tilde_n == p_n (mod 2 Z_(2)[A, B]) for n = 2..max_n
    for n in range(2, max_n + 1):
        if n % 2 == 0:
            lead = c[n][(n // 2, 0)]
            scale = Fraction(2) / lead
        else:
            lead = c[n][((n - 3) // 2, 1)]
            scale = Fraction(1) / lead
        c_tilde = poly_scale(c[n], scale)
        diff = poly_add(c_tilde, p[n], -1)
        for m, coeff in c_tilde.items():
            assert coeff.denominator % 2 == 1
        for m, coeff in diff.items():
            assert coeff.denominator % 2 == 1 and coeff.numerator % 2 == 0
        checks += 1

    # 4. Verify Hecke operator T(c_n) = (1 + 2^{2n-1}) c_n symbolically for n = 2..8
    # Using power sums of the roots e^3 = A e + B, evaluate sym_T(P) = sum_e P(15e^2 - 4A, 2e(11e^2 - 4A)) / 2
    # Express e^m recursively via e^3 = A e + B in basis {1, e, e^2} with coefficients in Q[A, B]:
    # Let rep[r] = [c0, c1, c2] meaning e^r = c0 + c1*e + c2*e^2; sum over 3 roots is 3*c0 + c1*p1 + c2*p2 = 3*c0 + 2A*c2!
    rep: list[tuple[Poly, Poly, Poly]] = [
        ({(0, 0): Fraction(1)}, {}, {}),
        ({}, {(0, 0): Fraction(1)}, {}),
        ({}, {}, {(0, 0): Fraction(1)}),
    ]
    for r in range(3, 25):
        c0, c1, c2 = rep[r - 1]
        # e * (c0 + c1 e + c2 e^2) = B*c2 + (c0 + A*c2)*e + c1*e^2
        rep.append((
            poly_mul(B_poly, c2),
            poly_add(c0, poly_mul(A_poly, c2)),
            c1,
        ))

    def eval_Ae_pow(j: int, l: int) -> Poly:
        """Compute (1/2) * sum_e (15 e^2 - 4 A)^j * (2 e (11 e^2 - 4 A))^l as element of Q[A,B]."""
        # Maintain polynomial in e represented as (p0, p1, p2) in Q[A,B]
        Ae_0, Ae_1, Ae_2 = poly_scale(A_poly, Fraction(-4)), {}, {(0, 0): Fraction(15)}
        # 2e(11e^2 - 4A) = 22 e^3 - 8 A e = 22(Ae+B) - 8Ae = 22B + 14 A e
        Be_0, Be_1, Be_2 = poly_scale(B_poly, Fraction(22)), poly_scale(A_poly, Fraction(14)), {}

        def prod_e(u: tuple[Poly, Poly, Poly], v: tuple[Poly, Poly, Poly]) -> tuple[Poly, Poly, Poly]:
            # Multiply modulo e^3 = A e + B
            coeffs: list[Poly] = [{} for _ in range(5)]
            for i in range(3):
                for jj in range(3):
                    coeffs[i + jj] = poly_add(coeffs[i + jj], poly_mul(u[i], v[jj]))
            out0, out1, out2 = coeffs[0], coeffs[1], coeffs[2]
            for deg_e in (3, 4):
                r0, r1, r2 = rep[deg_e]
                out0 = poly_add(out0, poly_mul(coeffs[deg_e], r0))
                out1 = poly_add(out1, poly_mul(coeffs[deg_e], r1))
                out2 = poly_add(out2, poly_mul(coeffs[deg_e], r2))
            return out0, out1, out2

        cur = ({(0, 0): Fraction(1)}, {}, {})
        for _ in range(j):
            cur = prod_e(cur, (Ae_0, Ae_1, Ae_2))
        for _ in range(l):
            cur = prod_e(cur, (Be_0, Be_1, Be_2))
        # Trace over 3 roots: 3*cur[0] + 0*cur[1] + (2A)*cur[2], divided by 2
        tr = poly_add(poly_scale(cur[0], Fraction(3)), poly_scale(poly_mul(A_poly, cur[2]), Fraction(2)))
        return poly_scale(tr, Fraction(1, 2))

    for n in range(2, 9):
        T_cn: Poly = {}
        for (j, l), coef in c[n].items():
            T_cn = poly_add(T_cn, poly_scale(eval_Ae_pow(j, l), coef))
        expected = poly_scale(c[n], Fraction(1 + (1 << (2 * n - 1))))
        assert T_cn == expected
        checks += 1

    # 5. Verify Q[A,B]_n = span_Q{ c_a c_{n-a} } for n = 4..14 & explicit paper identities for G_4^3, G_6^3
    for n in range(4, max_n + 1):
        basis = [poly_mul(c[a], c[n - a]) for a in range(2, (n // 2) + 1)]
        # Verify every degree-n monomial A^j B^l (2j+3l == n) lies in span
        for l in range(0, n // 3 + 1):
            rem = n - 3 * l
            if rem % 2 == 0:
                j = rem // 2
                mono: Poly = {(j, l): Fraction(1)}
                coeffs = solve_rational_linear_span(basis, mono)
                reconstructed: Poly = {}
                for cf, bp in zip(coeffs, basis):
                    reconstructed = poly_add(reconstructed, poly_scale(bp, cf))
                assert reconstructed == mono
                checks += 1

    # Explicit identities: G_4^3 = (7/6) G_4 G_8, G_6^3 = (143/50) G_6 G_{12} - (231/125) G_8 G_{10}
    # Since c_n(30 G_4, 70 G_6) = 2(2n-1) G_{2n}: G_{2n} = c_n / (2*(2n-1))
    G4 = poly_scale(c[2], Fraction(1, 6))
    G6 = poly_scale(c[3], Fraction(1, 10))
    G8 = poly_scale(c[4], Fraction(1, 14))
    G10 = poly_scale(c[5], Fraction(1, 18))
    G12 = poly_scale(c[6], Fraction(1, 22))
    assert poly_mul(G4, poly_mul(G4, G4)) == poly_scale(poly_mul(G4, G8), Fraction(7, 6))
    assert poly_mul(G6, poly_mul(G6, G6)) == poly_add(
        poly_scale(poly_mul(G6, G12), Fraction(143, 50)),
        poly_scale(poly_mul(G8, G10), Fraction(-231, 125)),
    )
    checks += 2

    payload = {
        "arxiv_id": "2611.36045",
        "cycle": 1065,
        "checks_passed": checks,
        "formula": "tilde_c_n == p_n mod 2; T(c_n)=(1+2^{2n-1})c_n",
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
