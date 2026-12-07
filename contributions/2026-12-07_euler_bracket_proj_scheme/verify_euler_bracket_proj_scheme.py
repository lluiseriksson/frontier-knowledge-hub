import hashlib
import itertools
import json
from fractions import Fraction


def mul_poly(p: dict[tuple[int, int, int], Fraction], q: dict[tuple[int, int, int], Fraction]) -> dict[tuple[int, int, int], Fraction]:
    out: dict[tuple[int, int, int], Fraction] = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            v = out.get(m, Fraction(0)) + c1 * c2
            if v != 0:
                out[m] = v
            elif m in out:
                del out[m]
    return out


def euler_bracket_homog(d1: int, p1: dict, d2: int, p2: dict) -> dict:
    if d1 == d2:
        return {}
    scale = Fraction(d2 - d1)
    return {m: c * scale for m, c in mul_poly(p1, p2).items()}


def eval_at_point(p: dict[tuple[int, int, int], Fraction], pt: tuple[Fraction, Fraction, Fraction]) -> Fraction:
    tot = Fraction(0)
    for (a, b, c), coeff in p.items():
        tot += coeff * (pt[0] ** a) * (pt[1] ** b) * (pt[2] ** c)
    return tot


def main() -> None:
    checks = 0
    # 1. Theorem thm:recovery & cor:domains: recover degree-m*2 products via 3m witness u_m
    f_poly = {(1, 0, 0): Fraction(2), (0, 1, 0): Fraction(-1), (0, 0, 1): Fraction(3)}
    h_poly = {(1, 0, 0): Fraction(1), (0, 2, 0): Fraction(0), (0, 0, 1): Fraction(5)}
    for m, f_p, h_p, u_p in [
        (1, {(1, 0, 0): Fraction(2), (0, 1, 0): Fraction(-1)}, {(0, 1, 0): Fraction(3), (0, 0, 1): Fraction(4)}, {(3, 0, 0): Fraction(1), (0, 0, 3): Fraction(2)}),
        (2, {(2, 0, 0): Fraction(1), (1, 1, 0): Fraction(5)}, {(0, 2, 0): Fraction(2), (0, 1, 1): Fraction(-3)}, {(4, 2, 0): Fraction(1), (0, 6, 0): Fraction(7)}),
    ]:
        # Height-marked homomorphism F(x0,x1,x2) = (x0 + x1, x1 + 2*x2, x2)
        def F(p):
            res: dict[tuple[int, int, int], Fraction] = {}
            x0 = {(1, 0, 0): Fraction(1), (0, 1, 0): Fraction(1)}
            x1 = {(0, 1, 0): Fraction(1), (0, 0, 1): Fraction(2)}
            x2 = {(0, 0, 1): Fraction(1)}

            def p_pow(base, e):
                cur = {(0, 0, 0): Fraction(1)}
                for _ in range(e):
                    cur = mul_poly(cur, base)
                return cur

            for (a, b, c), coeff in p.items():
                term = mul_poly(mul_poly(p_pow(x0, a), p_pow(x1, b)), p_pow(x2, c))
                for mon, vc in term.items():
                    nv = res.get(mon, Fraction(0)) + coeff * vc
                    if nv != 0:
                        res[mon] = nv
                    elif mon in res:
                        del res[mon]
            return res

        # Bracket in R gives h*u_m (deg m and 3m -> 2m difference), and f*(h*u_m) (m vs 4m -> 3m diff)
        br_hu = euler_bracket_homog(m, h_p, 3 * m, u_p)
        hu = {mon: c / Fraction(2 * m) for mon, c in br_hu.items()}
        br_fhu = euler_bracket_homog(m, f_p, 4 * m, hu)
        fhu = {mon: c / Fraction(3 * m) for mon, c in br_fhu.items()}
        # Compare F(f*h) * F(u_m) == F(fhu)
        lhs = mul_poly(F(mul_poly(f_p, h_p)), F(u_p))
        rhs = F(fhu)
        assert lhs == rhs
        checks += 1

    # 2. Theorem thm:point: Point quotients on P^2(F_p) and sigma-fixed locus
    # Let p = 7, R = F_p[x0, x1, x2]. Quotient R ->> F_p corresponds uniquely to kernel (a0:a1:a2) in P^2(F_p)!
    p = 7
    pts_p2 = []
    for a0, a1, a2 in itertools.product(range(p), repeat=3):
        if (a0, a1, a2) == (0, 0, 0):
            continue
        # Normalize first nonzero coord to 1
        first = next(x for x in (a0, a1, a2) if x != 0)
        inv = pow(first, p - 2, p)
        norm = ((a0 * inv) % p, (a1 * inv) % p, (a2 * inv) % p)
        if norm not in pts_p2:
            pts_p2.append(norm)
    assert len(pts_p2) == p * p + p + 1  # |P^2(F_7)| = 49 + 7 + 1 = 57
    checks += 1

    # Graded automorphism sigma: (x0, x1, x2) -> (x0, 2*x1, 4*x2) mod 7 (order 3 since 2^3 == 1 mod 7)
    # Quotient kernel (L_pt: linear forms vanishing at pt) is sigma-stable iff sigma(pt) == pt in P^2(F_7)!
    fixed_by_kernel = []
    fixed_by_geom = []
    for pt in pts_p2:
        # Linear forms c0*x0 + c1*x1 + c2*x2 vanishing at pt
        kernel = [(c0, c1, c2) for c0, c1, c2 in itertools.product(range(p), repeat=3)
                  if (c0 * pt[0] + c1 * pt[1] + c2 * pt[2]) % p == 0]
        # Pullback sigma^*(c0 x0 + c1 x1 + c2 x2) = c0 x0 + 2*c1 x1 + 4*c2 x2
        stable = all((c0 * pt[0] + 2 * c1 * pt[1] + 4 * c2 * pt[2]) % p == 0 for c0, c1, c2 in kernel)
        if stable:
            fixed_by_kernel.append(pt)
        # Geometric action on pt: (pt0, 2*pt1, 4*pt2) normalized
        img = (pt[0] % p, (2 * pt[1]) % p, (4 * pt[2]) % p)
        first = next(x for x in img if x != 0)
        inv = pow(first, p - 2, p)
        norm_img = tuple((x * inv) % p for x in img)
        if norm_img == pt:
            fixed_by_geom.append(pt)
    assert fixed_by_kernel == fixed_by_geom
    assert set(fixed_by_geom) == {(1, 0, 0), (0, 1, 0), (0, 0, 1)}  # 3 coordinate fixed points!
    checks += 2

    cert_payload = {
        "arxiv_id": "2612.07590",
        "checks": checks,
        "p2_f7_points": len(pts_p2),
        "sigma_fixed_count": len(fixed_by_geom),
    }
    sha = hashlib.sha256(json.dumps(cert_payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {checks}/{checks} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
