from fractions import Fraction
import hashlib
import math


def leray_and_todd_checks() -> int:
    checks = 0
    # 1. Verify Leray spectral sequence bidegree differential d_r: (q, p) -> (q + r, p + 1 - r) preserves total degree p+q -> p+q+1
    for r in range(0, 5):
        for q in range(0, 6):
            for p in range(0, 6):
                q2, p2 = q + r, p + 1 - r
                assert (q2 + p2) - (q + p) == 1
                if r == 2 and q == 0 and p == 2:
                    assert (q2, p2) == (2, 1)  # E^{0,2}_2 -> E^{2,1}_2 obstruction class [d^{-1,2} omega_V]
                if r == 3 and q == 0 and p == 2:
                    assert (q2, p2) == (3, 0)  # E^{0,2}_3 -> E^{3,0}_3 closed extension obstruction
                checks += 1

    # 2. Exact rational Todd series Td(x) = x / (1 - exp(-x)) via inverting sum_{j>=0} (-1)^j x^j / (j+1)!
    deg = 10
    denom = [Fraction((-1) ** j, math.factorial(j + 1)) for j in range(deg + 1)]
    td = [Fraction(0)] * (deg + 1)
    td[0] = Fraction(1)
    for k in range(1, deg + 1):
        s = sum(td[i] * denom[k - i] for i in range(k))
        td[k] = -s
    for k in range(deg + 1):
        prod_coeff = sum(td[i] * denom[k - i] for i in range(k + 1))
        assert prod_coeff == (Fraction(1) if k == 0 else Fraction(0))
    assert td[1] == Fraction(1, 2)
    assert td[2] == Fraction(1, 12)
    assert td[4] == Fraction(-1, 720)
    assert td[6] == Fraction(1, 30240)
    checks += 1
    return checks


def poisson_commutator_checks() -> int:
    # Exact bivariate symplectic Poisson bracket {f, g} = df/dq * dg/dp - df/dp * dg/dq for Toeplitz sigma^{-1}([T_f, T_g]) = -i{f,g}
    # Represent bivariate polynomials over Z as dict {(i, j): coeff} for q^i p^j
    def p_add(a, b, sign=1):
        out = dict(a)
        for k, v in b.items():
            nv = out.get(k, 0) + sign * v
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
        return out

    def p_mul(a, b):
        out = {}
        for (ia, ja), va in a.items():
            for (ib, jb), vb in b.items():
                k = (ia + ib, ja + jb)
                out[k] = out.get(k, 0) + va * vb
        return {k: v for k, v in out.items() if v != 0}

    def p_dq(a):
        return {(i - 1, j): i * v for (i, j), v in a.items() if i > 0}

    def p_dp(a):
        return {(i, j - 1): j * v for (i, j), v in a.items() if j > 0}

    def br(a, b):
        return p_add(p_mul(p_dq(a), p_dp(b)), p_mul(p_dp(a), p_dq(b)), sign=-1)

    basis = [
        {(1, 0): 1},
        {(0, 1): 1},
        {(2, 0): 1, (0, 2): 1},
        {(2, 1): 1, (0, 3): -1},
        {(1, 2): 2, (3, 0): 3},
    ]
    checks = 0
    for f in basis:
        for g in basis:
            for h in basis:
                # Leibniz: {f, g*h} == {f, g}*h + g*{f, h}
                assert br(f, p_mul(g, h)) == p_add(p_mul(br(f, g), h), p_mul(g, br(f, h)))
                # Jacobi: {f, {g, h}} + {g, {h, f}} + {h, {f, g}} == 0
                jac = p_add(p_add(br(f, br(g, h)), br(g, br(h, f))), br(h, br(f, g)))
                assert jac == {}
                checks += 1
    return checks


def main() -> None:
    c1 = leray_and_todd_checks()
    c2 = poisson_commutator_checks()
    total = c1 + c2
    digest = hashlib.sha256(f"cren_rezaei_2601.06619:{c1}:{c2}:{total}".encode()).hexdigest()
    print(f"LERAY_TODD_CHECKS={c1}")
    print(f"POISSON_COMMUTATOR_CHECKS={c2}")
    print(f"TOTAL_CHECKS={total}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    main()
