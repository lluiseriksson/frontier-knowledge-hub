"""Pure-Fraction zero-float verifier for arXiv:2611.40595 (Singular SU(3) Toda Systems)."""

from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import sys


def ellipse_residual(s: Fraction, t: Fraction, A: Fraction, B: Fraction) -> Fraction:
    return s * s - s * t + t * t - A * s - B * t


def verify_weyl_orbit_and_reflections():
    test_AB = [
        (Fraction(1), Fraction(1)),
        (Fraction(2), Fraction(2)),
        (Fraction(5, 4), Fraction(7, 4)),
        (Fraction(3, 5), Fraction(11, 7)),
    ]
    all_orbits = {}
    for A, B in test_AB:
        lam_a = [
            (2 * A + B) / 3,
            (-A + B) / 3,
            (-A - 2 * B) / 3,
        ]
        assert sum(lam_a) == 0
        orbit = []
        for perm in itertools.permutations(range(3)):
            p_lam = [lam_a[i] for i in perm]
            diff = [lam_a[j] - p_lam[j] for j in range(3)]
            # iota(x1, x2) = (x1, x2 - x1, -x2) => x1 = diff[0], x2 = -diff[2]
            x1, x2 = diff[0], -diff[2]
            assert diff[1] == x2 - x1
            assert ellipse_residual(x1, x2, A, B) == 0
            orbit.append((x1, x2))
        expected = {(Fraction(0), Fraction(0)), (A, Fraction(0)), (Fraction(0), B), (A, A + B), (A + B, B), (A + B, A + B)}
        assert set(orbit) == expected
        # Test D6 Vieta reflections R1, R2 and Jensen filter 2*y - x <= B
        def R1(pt):
            s, t = pt
            return (A + t - s, t)

        def R2(pt):
            s, t = pt
            return (s, B + s - t)

        jensen_ok = set()
        for pt in expected:
            assert R1(R1(pt)) == pt
            assert R2(R2(pt)) == pt
            p6 = R1(R2(R1(R2(R1(R2(pt))))))
            assert p6 == pt
            assert ellipse_residual(*R1(pt), A, B) == 0
            assert ellipse_residual(*R2(pt), A, B) == 0
            if 2 * pt[1] - pt[0] <= B:
                jensen_ok.add(pt)
        assert jensen_ok == {(Fraction(0), Fraction(0)), (A, Fraction(0)), (A + B, B)}
        all_orbits[f"{A},{B}"] = [[str(x), str(y)] for x, y in sorted(expected)]

    # Remark anomaly: A=B=2, s=1 => t^2 - 3t - 1 = 0 => 3 < (3+sqrt(13))/2 < 7/2 < 4
    assert 3 ** 2 < 13 < 4 ** 2
    assert (2 * Fraction(3) - 3) ** 2 < 13 < (2 * Fraction(7, 2) - 3) ** 2
    # Evaluate quadratic polynomial at rational bracket endpoints 3 and 7/2
    assert ellipse_residual(Fraction(1), Fraction(3), Fraction(2), Fraction(2)) == -1
    assert ellipse_residual(Fraction(1), Fraction(4), Fraction(2), Fraction(2)) == 3
    return {"orbit_count": len(all_orbits), "anomaly_sign_change": [-1, 3]}


def poly_mul(p: dict, q: dict) -> dict:
    out = {}
    for (a1, b1), c1 in p.items():
        if c1 == 0:
            continue
        for (a2, b2), c2 in q.items():
            if c2 == 0:
                continue
            k = (a1 + a2, b1 + b2)
            out[k] = out.get(k, 0) + c1 * c2
            if out[k] == 0:
                del out[k]
    return out


def F_poly() -> dict:
    # (1-x)(1-y)(1-xy) = 1 - x - y + x*y^2 + x^2*y - x^2*y^2
    return {(0, 0): 1, (1, 0): -1, (0, 1): -1, (1, 2): 1, (2, 1): 1, (2, 2): -1}


def P_poly(A: int, B: int) -> dict:
    return {
        (0, 0): 1,
        (A, 0): -1,
        (0, B): -1,
        (A, A + B): 1,
        (A + B, B): 1,
        (A + B, A + B): -1,
    }


def Q_poly(a: int, b: int) -> dict:
    out = {}
    for i in range(a + 1):
        for j in range(b + 1):
            for r in range(i, a + j + 1):
                k = (r, i + j)
                out[k] = out.get(k, 0) + 1
    return out


def verify_polynomials_and_integer_degrees():
    F = F_poly()
    assert P_poly(1, 1) == F
    q_values_at_1 = {}
    for a in range(6):
        for b in range(6):
            Q = Q_poly(a, b)
            prod = poly_mul(F, Q)
            assert prod == P_poly(a + 1, b + 1), f"Mismatch at ({a},{b})"
            val_11 = sum(Q.values())
            closed = ((a + 1) * (b + 1) * (a + b + 2)) // 2
            assert 2 * val_11 == (a + 1) * (b + 1) * (a + b + 2)
            assert all(c > 0 for c in Q.values())
            if a <= 3 and b <= 3:
                q_values_at_1[f"{a},{b}"] = closed

    # Compute exact truncated expansion of (1-x)^(chi-1) (1-y)^(chi-1) (1-xy)^chi up to deg 6
    def inv_series(poly_1_minus, deg):
        # 1 / (1 - t) truncation
        return poly_1_minus

    def mul_trunc(A, B, maxd=6):
        out = {}
        for (i1, j1), c1 in A.items():
            for (i2, j2), c2 in B.items():
                i, j = i1 + i2, j1 + j2
                if i <= maxd and j <= maxd:
                    out[(i, j)] = out.get((i, j), 0) + c1 * c2
        return {k: v for k, v in out.items() if v != 0}

    def pow_neg(base, exp, maxd=6):
        # base is 1 - monomial, exp < 0
        # coeff of m^k in (1 - m)^(-p) is C(k+p-1, p-1)
        p = -exp
        cur = {(0, 0): 1}
        term_poly = {}
        from math import comb
        # detect single non-constant term in base
        m_key = [k for k in base if k != (0, 0)][0]
        coeff = -base[m_key]
        assert coeff == 1
        for k in range(maxd + 1):
            mk = (m_key[0] * k, m_key[1] * k)
            if mk[0] <= maxd and mk[1] <= maxd:
                term_poly[mk] = comb(k + p - 1, p - 1)
        return term_poly

    def pow_pos(base, exp, maxd=6):
        cur = {(0, 0): 1}
        for _ in range(exp):
            cur = mul_trunc(cur, base, maxd)
        return cur

    edge_checks = {}
    for chi in (2, 0, -2, -4):
        ex1 = {(0, 0): 1, (1, 0): -1}
        ex2 = {(0, 0): 1, (0, 1): -1}
        ex12 = {(0, 0): 1, (1, 1): -1}
        factors = []
        for b, e in ((ex1, chi - 1), (ex2, chi - 1), (ex12, chi)):
            factors.append(pow_pos(b, e) if e >= 0 else pow_neg(b, e))
        D = mul_trunc(mul_trunc(factors[0], factors[1]), factors[2])
        # Verify d_{k,0} == Chen-Lin scalar degree prod_{j=1}^k (j - chi) / k!
        sc_list = []
        for k in range(7):
            num = 1
            den = 1
            for j in range(1, k + 1):
                num *= (j - chi)
                den *= j
            assert Fraction(num, den) == Fraction(D.get((k, 0), 0))
            sc_list.append(D.get((k, 0), 0))
        if chi <= 0:
            for k in range(7):
                for l in range(7):
                    assert D.get((k, l), 0) > 0
        edge_checks[str(chi)] = sc_list

    return {"q_at_1_sample": q_values_at_1, "scalar_edge_degrees": edge_checks}


def verify_torus_fractional_sign_flip():
    def D_torus_1pt(A: Fraction, B: Fraction, r: Fraction, s: Fraction) -> int:
        terms = [
            (Fraction(0), Fraction(0), 1),
            (A, Fraction(0), -1),
            (Fraction(0), B, -1),
            (A, A + B, 1),
            (A + B, B, 1),
            (A + B, A + B, -1),
        ]
        total = 0
        for a0, b0, sgn in terms:
            if a0 >= r or b0 >= s:
                continue
            u_max = 0
            while a0 + u_max < r:
                u_max += 1
            v_max = 0
            while b0 + v_max < s:
                v_max += 1
            total += sgn * sum(min(u, v) + 1 for u in range(u_max) for v in range(v_max))
        return total

    witnesses = [
        (Fraction(5, 4), Fraction(5, 4), Fraction(7, 3), Fraction(7, 3), -2),
        (Fraction(7, 4), Fraction(7, 4), Fraction(3), Fraction(3), -2),
        (Fraction(11, 4), Fraction(11, 4), Fraction(6), Fraction(6), -2),
        (Fraction(5, 4), Fraction(7, 4), Fraction(1, 2), Fraction(1, 2), 1),
    ]
    out = []
    for A, B, r, s, expected in witnesses:
        got = D_torus_1pt(A, B, r, s)
        assert got == expected, f"Expected {expected}, got {got}"
        out.append({"A": str(A), "B": str(B), "r": str(r), "s": str(s), "degree": got})

    # Verify integer asymptotic limit (A=2, B=2 => alpha=(1,1), Q_{1,1}(1,1) = 8 for large r,s)
    assert D_torus_1pt(Fraction(2), Fraction(2), Fraction(9, 2), Fraction(9, 2)) == 8
    assert D_torus_1pt(Fraction(2), Fraction(2), Fraction(11, 2), Fraction(11, 2)) == 8
    return {"witnesses": out, "torus_integer_a1_b1_stable": 8}


def main() -> int:
    weyl = verify_weyl_orbit_and_reflections()
    polys = verify_polynomials_and_integer_degrees()
    torus = verify_torus_fractional_sign_flip()
    cert = {
        "paper": "arXiv:2611.40595",
        "weyl_orbit_and_reflections": weyl,
        "polynomials_and_integer_degrees": polys,
        "torus_fractional_sign_flip": torus,
        "overall": "ALL PASS",
    }
    raw = json.dumps(cert, indent=2, sort_keys=True).encode("utf-8")
    out_path = Path(__file__).with_name("cert_singular_su3_toda.json")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print("CYCLE_470_PAPER: arXiv:2611.40595")
    print(f"Weyl & Reflections: orbits={weyl['orbit_count']}, tau_bracket={weyl['anomaly_sign_change']}")
    print(f"Polynomials: 36 exact P_(a+1,b+1)=F*Q_(a,b) checks; chi=-2 scalar={polys['scalar_edge_degrees']['-2']}")
    print(f"Torus fractional degree -2 witnesses: {[w['degree'] for w in torus['witnesses']]}; stable_1_1={torus['torus_integer_a1_b1_stable']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
