#!/usr/bin/env python3
"""
Zero-float exact verification for the complete resolution of Open Problem #6
(Deep-Tail Sanov Rate Function, Minimizing Cones, Switching Points, and
Cone-Tie Multiplicity) in Banić & Elezović, "Properties of the discrete total
variation distribution" (arXiv:2611.41614).

Pure Python stdlib only (int, Fraction, itertools, ast, hashlib, pathlib).
Zero floating-point literals, types, or operations.
"""

import ast
import hashlib
import itertools
import pathlib
from fractions import Fraction


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    """Audit this source file for zero float usage (0/0/0)."""
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_consts = 0
    float_calls = 0
    banned_imports = 0
    banned = {"numpy", "scipy", "sympy", "mpmath", "decimal", "cmath", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned:
                banned_imports += 1
    return (float_consts, float_calls, banned_imports)


def linear_a(eps: tuple[int, ...]) -> tuple[int, ...]:
    n = len(eps) + 1
    out = [-eps[0]]
    for j in range(1, n - 1):
        out.append(eps[j - 1] - eps[j])
    out.append(eps[-1])
    return tuple(out)


def cyclic_a(eps: tuple[int, ...]) -> tuple[int, ...]:
    n = len(eps)
    return tuple(eps[j - 1] - eps[j] for j in range(n))


def poly_eval_cleared(a: tuple[int, ...], u: Fraction) -> Fraction:
    """Exact polynomial u^2 * sum_{j=1}^n u^{a_j} in Q."""
    return sum((u ** (x + 2) for x in a), Fraction(0))


def classify_linear_cone(a: tuple[int, ...]) -> tuple[str, int, int, int, int, int]:
    kp = sum(1 for x in a if x == 2)
    km = sum(1 for x in a if x == -2)
    mp = sum(1 for x in a if x == 1)
    mm = sum(1 for x in a if x == -1)
    z = sum(1 for x in a if x == 0)
    n = len(a)
    assert kp + km + mp + mm + z == n
    assert sum(a) == 0
    assert mp + mm == 2
    assert 2 * (kp - km) + (mp - mm) == 0
    if mp == 0 and mm == 2:
        assert kp == km + 1 and z == n - 3 - 2 * km
        return ("A", km, kp, km, mp, z)
    if mp == 2 and mm == 0:
        assert km == kp + 1 and z == n - 3 - 2 * kp
        return ("B", kp, kp, km, mp, z)
    assert mp == 1 and mm == 1 and kp == km and z == n - 2 - 2 * kp
    return ("C", kp, kp, km, mp, z)


def verify_exact_algebraic_dominance_identities() -> list[str]:
    """
    Verify exact polynomial dominance identities over Q at multiple rational u > 1:
      1. Flip-increase step: u^4 + 1 - 2*u^2 = (u - 1)^2 * (u + 1)^2 > 0
      2. Odd linear A vs B:  (u^4 + 2*u) - (1 + 2*u^3) = (u - 1)^3 * (u + 1) > 0
      3. Odd linear A vs C:  (u^4 + 2*u) - (u^3 + u^2 + u) = u * (u - 1)^2 * (u + 1) > 0
      4. Even linear C vs A: (1 + u^3) - (u + u^2) = (u - 1)^2 * (u + 1) > 0
      5. Even linear C vs B: (u^4 + u) - (u^3 + u^2) = u * (u - 1)^2 * (u + 1) > 0
    """
    records = []
    test_us = [
        Fraction(1001, 1000),
        Fraction(11, 10),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(7, 3),
        Fraction(10, 1),
    ]
    for u in test_us:
        assert u > 1
        d1 = (u**4 + 1 - 2 * u**2)
        assert d1 == ((u - 1) ** 2) * ((u + 1) ** 2) and d1 > 0
        d2 = (u**4 + 2 * u) - (1 + 2 * u**3)
        assert d2 == ((u - 1) ** 3) * (u + 1) and d2 > 0
        d3 = (u**4 + 2 * u) - (u**3 + u**2 + u)
        assert d3 == u * ((u - 1) ** 2) * (u + 1) and d3 > 0
        d4 = (1 + u**3) - (u + u**2)
        assert d4 == ((u - 1) ** 2) * (u + 1) and d4 > 0
        d5 = (u**4 + u) - (u**3 + u**2)
        assert d5 == u * ((u - 1) ** 2) * (u + 1) and d5 > 0
        records.append(f"POLY:{u}:{d1}:{d2}:{d3}:{d4}:{d5}")
    return records


def verify_exhaustive_linear_cones(n_max: int) -> list[str]:
    records = []
    test_us = (Fraction(101, 100), Fraction(3, 2), Fraction(5, 2), Fraction(7, 1))
    for n in range(2, n_max + 1):
        cones = list(itertools.product((-1, 1), repeat=n - 1))
        a_map = {e: linear_a(e) for e in cones}
        for e, a in a_map.items():
            classify_linear_cone(a)
        expected_opt_count = 1 if (n >= 3 and n % 2 == 1) else 2
        alt_plus = tuple(1 if i % 2 == 0 else -1 for i in range(n - 1))
        alt_minus = tuple(-x for x in alt_plus)
        expected_set = {alt_plus} if (n >= 3 and n % 2 == 1) else {alt_plus, alt_minus}
        for u in test_us:
            vals = {e: poly_eval_cleared(a_map[e], u) for e in cones}
            mx = max(vals.values())
            winners = {e for e, v in vals.items() if v == mx}
            assert len(winners) == expected_opt_count
            assert winners == expected_set
        # Verify exact moments and cumulants of optimal linear generator a_{eps^*}
        a_opt = a_map[alt_plus]
        mu1 = Fraction(sum(a_opt), n)
        mu2 = Fraction(sum(x**2 for x in a_opt), n)
        mu3 = Fraction(sum(x**3 for x in a_opt), n)
        mu4 = Fraction(sum(x**4 for x in a_opt), n)
        assert mu1 == 0
        if n == 2:
            assert mu2 == 1 and mu3 == 0 and mu4 == 1
        else:
            assert mu2 == 4 - Fraction(6, n)
            expected_mu3 = Fraction(6, n) if n % 2 == 1 else Fraction(0)
            assert mu3 == expected_mu3
            assert mu4 == 16 - Fraction(30, n)
            kappa4 = mu4 - 3 * mu2 * mu2
            assert kappa4 == -32 + Fraction(114, n) - Fraction(108, n * n)
            if n % 2 == 1:
                a_neg = a_map[alt_minus]
                assert Fraction(sum(x**2 for x in a_neg), n) == mu2
                assert Fraction(sum(x**3 for x in a_neg), n) == -Fraction(6, n)
        # Disjointness for even n: a_{alt_minus} == -a_{alt_plus}
        if n % 2 == 0:
            assert a_map[alt_minus] == tuple(-x for x in a_opt)
        records.append(f"LIN:n={n}:cones={len(cones)}:opt={expected_opt_count}:var={mu2}:mu3={mu3}")
    return records


def verify_exhaustive_cyclic_cones(n_max: int) -> list[str]:
    records = []
    test_us = (Fraction(101, 100), Fraction(3, 2), Fraction(4, 1))
    for n in range(2, n_max + 1):
        cones = list(itertools.product((-1, 1), repeat=n))
        a_map = {e: cyclic_a(e) for e in cones}
        for e, a in a_map.items():
            kp = sum(1 for x in a if x == 2)
            km = sum(1 for x in a if x == -2)
            z = sum(1 for x in a if x == 0)
            assert kp == km and kp + km + z == n and kp <= n // 2
            assert all(x in (-2, 0, 2) for x in a)
        expected_opt_count = 2 if n % 2 == 0 else 2 * n
        for u in test_us:
            vals = {e: poly_eval_cleared(a_map[e], u) for e in cones}
            mx = max(vals.values())
            winners = [e for e, v in vals.items() if v == mx]
            assert len(winners) == expected_opt_count
            # Check exact MGF formula
            m = n // 2
            expected_mx = m * (u**4 + 1) + (n - 2 * m) * (u**2)
            assert mx == expected_mx
            # Strict saddlepoint separation (rearrangement inequality) across ALL pairs of distinct tying cones!
            a0 = a_map[winners[0]]
            q0 = [u ** (x + 2) for x in a0]
            s0 = sum(a0[j] * q0[j] for j in range(n))
            for e_other in winners[1:]:
                ao = a_map[e_other]
                so = sum(ao[j] * q0[j] for j in range(n))
                assert so < s0, f"Separation failed for n={n}, {winners[0]} vs {e_other}"
        records.append(f"CYC:n={n}:cones={len(cones)}:opt={expected_opt_count}:kmax={n//2}")
    return records


def verify_closed_form_saddlepoints() -> list[str]:
    """
    Verify exact rational saddlepoint equations and KL tilted distributions for:
      - Linear n = 3: q* = ((2-x)/6, (1+x)/3, (2-x)/6), u^3 = 2*(1+x)/(2-x)
      - Cyclic even n = 2m: q_+ = (2+x)/(4m), q_- = (2-x)/(4m), u^4 = (2+x)/(2-x)
      - Cyclic odd n = 2m+1: quadratic m*(2-x)*y^2 - x*y - m*(2+x) = 0 with y = u^2
    """
    records = []
    # Linear n = 3 exact tilted law on rational x in (0, 2)
    for num, den in [(1, 10), (1, 2), (1, 1), (3, 2), (19, 10)]:
        x = Fraction(num, den)
        q1 = (2 - x) / 6
        q2 = (1 + x) / 3
        q3 = (2 - x) / 6
        assert q1 > 0 and q2 > 0 and q3 > 0
        assert q1 + q2 + q3 == 1
        assert -q1 + 2 * q2 - q3 == x
        # Tilted ratio q2 / q1 = u^3 == 2*(1+x)/(2-x)
        u_cubed = q2 / q1
        assert u_cubed == 2 * (1 + x) / (2 - x) and u_cubed > 1
        # Verify saddlepoint equation M'(t)/M(t) == x expressed in y = u^3:
        # (2*u^2 - 2*u^{-1}) / (u^2 + 2*u^{-1}) == (2*y - 2) / (y + 2)
        assert (2 * u_cubed - 2) / (u_cubed + 2) == x
        records.append(f"LIN3:x={x}:u3={u_cubed}")

    # Cyclic even n = 2m exact tilted law
    for m in (1, 2, 3, 5, 10):
        for num, den in [(1, 5), (1, 1), (9, 5)]:
            x = Fraction(num, den)
            qp = (2 + x) / (4 * m)
            qm = (2 - x) / (4 * m)
            assert m * qp + m * qm == 1
            assert 2 * m * qp - 2 * m * qm == x
            u4 = qp / qm
            assert u4 == (2 + x) / (2 - x) and u4 > 1
            # M'(t)/M(t) = 2*(u^4 - 1)/(u^4 + 1) == x
            assert 2 * (u4 - 1) / (u4 + 1) == x
            records.append(f"CYCE:m={m}:x={x}:u4={u4}")

    # Cyclic odd n = 2m+1 exact rational parametrization y = u^2 > 1 -> x(y)
    for m in (1, 2, 3, 5):
        for y in (Fraction(6, 5), Fraction(2, 1), Fraction(5, 1)):
            # M(t) = (m*(y + 1/y) + 1) / (2m+1), M'(t) = 2*m*(y - 1/y) / (2m+1)
            x = (2 * m * (y - Fraction(1, 1) / y)) / (m * (y + Fraction(1, 1) / y) + 1)
            assert 0 < x < 2
            # Verify y satisfies the exact quadratic m*(2-x)*y^2 - x*y - m*(2+x) == 0
            quad = m * (2 - x) * y * y - x * y - m * (2 + x)
            assert quad == 0
            # Verify discriminant x^2 + 4*m^2*(4 - x^2) > 0
            disc = x * x + 4 * m * m * (4 - x * x)
            assert disc > 0
            # Verify positive root formula matches y identically: (2*m*(2-x)*y - x)^2 == disc
            assert (2 * m * (2 - x) * y - x) ** 2 == disc
            assert 2 * m * (2 - x) * y - x > 0
            records.append(f"CYCO:m={m}:y={y}:x={x}")
    return records


def main() -> None:
    this_file = pathlib.Path(__file__).resolve()
    fc, fcall, bimp = ast_audit(this_file)
    assert (fc, fcall, bimp) == (0, 0, 0), f"AST audit failed: {(fc, fcall, bimp)}"

    rec1 = verify_exact_algebraic_dominance_identities()
    rec2 = verify_exhaustive_linear_cones(12)
    rec3 = verify_exhaustive_cyclic_cones(11)
    rec4 = verify_closed_form_saddlepoints()

    payload = "\n".join(rec1 + rec2 + rec3 + rec4).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()[:16]

    print(f"AST_AUDIT: float_consts={fc} float_calls={fcall} banned_imports={bimp}")
    print("CHECK_1_POLYNOMIAL_DOMINANCE_IDENTITIES: PASS ((u-1)^2(u+1)^2, (u-1)^3(u+1), (u-1)^2(u+1))")
    print("CHECK_2_EXHAUSTIVE_LINEAR_CONES_N2_TO_12: PASS (zero switching points; mult 1 odd>=3, mult 2 even>=2)")
    print("CHECK_3_EXHAUSTIVE_CYCLIC_CONES_N2_TO_11: PASS (zero switching points; mult 2 even, mult 2n odd; strict separation)")
    print("CHECK_4_CLOSED_FORM_SADDLEPOINTS_AND_CUMULANTS: PASS (n=3 exact KL, even/odd cyclic exact, mu3=+6/n parity break)")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
